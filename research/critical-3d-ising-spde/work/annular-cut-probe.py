"""Summarize midpoint samples by the independent pair of spin histories."""
import argparse
import collections
import csv
import gzip
import importlib.util
import math
import statistics
import sys
from pathlib import Path

sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("annular_stats", Path(__file__).with_name("annular-probe.py"))
stats = importlib.util.module_from_spec(spec)
spec.loader.exec_module(stats)

BETA = .221654626
P0 = .65
P = -math.expm1(-4*BETA)
MISS = 1 - P/P0
REPEATS = 256


def mean(values):
    return statistics.fmean(values)


def sem(values):
    return math.sqrt(statistics.variance(values)/len(values))


def average_log_evidence(histogram, null):
    """Fixed mixture of mean-null e-values for independent [0,1] observations."""
    logs = []
    for j in range(17):
        bet = 2.0**(-j)
        log_weight = math.log(.5 if j == 0 else .5/16)
        log_value = log_weight
        for x, n in histogram.items():
            factor = (1-bet)+bet*x/null
            if factor <= 0:
                log_value = -math.inf
                break
            log_value += n*math.log(factor)
        logs.append(log_value)
    largest = max(logs)
    return largest + math.log(sum(math.exp(z-largest) for z in logs))


def bounded_lower(values, alpha=.05):
    if not any(values):
        return 0.0
    histogram = collections.Counter(values)
    # At the sample mean each product is at most one by AM-GM. Scaling the
    # bracket also resolves very small, strictly positive min-cut certificates.
    left, right = 0., mean(values)
    target = -math.log(alpha)
    for _ in range(40):
        middle = (left+right)/2
        if average_log_evidence(histogram, middle) >= target:
            left = middle
        else:
            right = middle
    return left


def bounded_upper(values, alpha=.05):
    return 1-bounded_lower([1-x for x in values], alpha)


def read_rows(path):
    opener = gzip.open if str(path).endswith(".gz") else open
    with opener(path, "rt", newline="") as stream:
        return list(csv.DictReader(stream))


def verify_replay(clusters, baseline):
    expected = {}
    for row in read_rows(baseline):
        if int(row["R"]) != 4:
            continue
        for t in (2,8):
            expected[int(row["tau"]), t, int(row["first_trial"])] = int(row[f"no_at_{t}R2"])
    actual = collections.Counter()
    for (tau,t), records in clusters.items():
        for i,record in records.items():
            actual[tau,t,(i//128)*128] += record["old"]
    if dict(actual) != expected:
        raise ValueError("original midpoint counts did not replay exactly in all 128-trial blocks")


def load_clusters(path, backbone_path):
    clusters = collections.defaultdict(dict)
    hist = collections.defaultdict(collections.Counter)
    pruned = {}
    for row in read_rows(backbone_path):
        address = tuple(int(row[k]) for k in ("tau","trial","T_over_R2","draw_group"))
        if address in pruned:
            raise ValueError("duplicate backbone measurement")
        pruned[address] = tuple(int(row[k]) for k in
                                ("cut_whole","cut_inner","cut_outer","backbone_inner","backbone_outer"))
    for row in read_rows(path):
        tau, i, t, group = [int(row[x]) for x in ("tau","trial","T_over_R2","draw_group")]
        if int(row["R"]) != 4:
            raise ValueError("unexpected radius")
        key = tau,t
        cells = clusters[key]
        site, old = int(row["site_no"]), int(row["old_no"])
        if i not in cells:
            cells[i] = {"site":site, "old":old, "groups":0, "final":0, "candidate":0,
                        "halves":[0,0], "cut":[], "edges":int(row["site_edges"])}
        record = cells[i]
        if group != record["groups"] or site != record["site"] or old != record["old"]:
            raise ValueError("invalid draw group or replay record")
        final, cand = int(row["physical_no_64"]), int(row["candidate_no_64"])
        if not 64*site <= cand <= final <= 64:
            raise ValueError("nested event counts")
        record["groups"] += 1
        record["final"] += final
        record["halves"][group//2] += final
        record["candidate"] += cand
        k, left, right = (int(row[x]) for x in ("cut_whole","cut_inner","cut_outer"))
        if i%4 == 0:
            if not 0 <= k <= min(left,right):
                raise ValueError("invalid measured cut")
            if 1<=k<=6:
                check,old_left,old_right,new_left,new_right=pruned.pop((tau,i,t,group))
                if (check,old_left,old_right)!=(k,left,right) or not(k<=new_left<=left and k<=new_right<=right):
                    raise ValueError("inconsistent backbone")
            else:
                new_left,new_right=left,right
            record["cut"].append((k,left,right,new_left,new_right))
            for part,value in (("whole",k),("inner",left),("outer",right)):
                hist[tau,t,part][value] += 1
        elif (k,left,right) != (-1,-1,-1):
            raise ValueError("unexpected flow record")
    if pruned or set(clusters) != {(0,2),(0,8),(4,2),(4,8)}:
        raise ValueError("incomplete windows")
    for records in clusters.values():
        if set(records) != set(range(4096)) or any(r["groups"] != 4 for r in records.values()):
            raise ValueError("incomplete independent trajectories")
    return clusters,hist


def make_summary(tau,t,records):
    n = len(records)
    by_id = [records[i] for i in range(n)]
    site = [r["site"] for r in by_id]
    final = [r["final"]/REPEATS for r in by_id]
    candidate = [r["candidate"]/REPEATS for r in by_id]
    old = [r["old"] for r in by_id]
    stage1 = [x-y for x,y in zip(candidate,site)]
    stage2 = [x-y for x,y in zip(final,candidate)]
    edges = [x-y for x,y in zip(final,site)]
    # iid site histories; the only repeated observations here are fresh midpoint draws.
    within = mean(x*(1-x)*REPEATS/(REPEATS-1) for x in final)
    var_one = statistics.variance(final)+(1-1/REPEATS)*within
    first = [r["halves"][0]>0 for r in by_id]
    last = [r["halves"][1]/128 for r in by_id]
    n1,n2 = sum(first),sum(x>0 for x in last)
    both = sum(a and b>0 for a,b in zip(first,last))
    numerator = sum(math.comb(n1,j)*math.comb(n-n1,n2-j)
                    for j in range(both,min(n1,n2)+1) if n2-j<=n-n1)
    logp = math.log10(numerator)-math.log10(math.comb(n,n2))
    share = sum(a*b for a,b in zip(first,last))/sum(last) if any(last) else None
    share_se = sem([(a-share)*b for a,b in zip(first,last)])/mean(last) if share is not None else ""
    ordered = sorted(range(n),key=lambda i: (by_id[i]["edges"],i))
    bottom = ordered[:n//4]
    low_edges_amount = sum(final[i] for i in bottom)
    out = {"R":4,"tau":tau,"T_over_R2":t,"n":n,"midpoints":REPEATS,
           "old_no":sum(old),"sites_no":sum(site),"physical_no":sum(r["final"] for r in by_id),
           "candidate_no":sum(r["candidate"] for r in by_id),"states_with_any_physical_no":sum(x>0 for x in final),
           "max_physical_no_in_state":max(r["final"] for r in by_id),
           "physical_rate":mean(final),"physical_cluster_se":sem(final),
           "physical_lower95":bounded_lower(final),"physical_upper95":bounded_upper(final),
           "physical_lower95_over20":bounded_lower(final,.05/20),
           "physical_upper95_over20":bounded_upper(final,.05/20),
           "physical_upper95_via_any_failure":stats.upper(sum(x>0 for x in final),n,.05),
           "candidate_rate":mean(candidate),"candidate_cluster_se":sem(candidate),
           "site_upper95":stats.upper(sum(site),n,.05),
           "stage1_rate":mean(stage1),"stage1_se":sem(stage1),
           "stage2_rate":mean(stage2),"stage2_se":sem(stage2),
           "edge_only_rate":mean(edges),"edge_only_se":sem(edges),
           "mean_site_edges":mean(r["edges"] for r in by_id),
           "lowest_edge_quartile_max_edges":by_id[bottom[-1]]["edges"],
           "lowest_edge_quartile_rate":low_edges_amount/len(bottom),
           "remaining_edge_quartiles_rate":(sum(final)-low_edges_amount)/(n-len(bottom)),
           "lowest_edge_quartile_failure_share":low_edges_amount/sum(final) if any(final) else "",
           "flagged_early128":n1,"flagged_late128":n2,"flagged_both_halves":both,
           "expected_both_if_independent":n1*n2/n,"halves_log10_fisher_p":min(logp,0.),
           "heldout_failure_share_on_flagged":share if share is not None else "",
           "heldout_share_cluster_se":share_se,
           "conditional_edge_var_est":within,
           "spin_geometry_var_est":statistics.variance(final)-within/REPEATS,
           "one_draw_se_est":math.sqrt(var_one/n),
           "one_draw_to_repeated_se":math.sqrt(var_one/statistics.variance(final)) if statistics.variance(final)>0 else ""}
    lower_edge = bounded_lower(edges,.025)
    upper_site = stats.upper(sum(site),n,.025)
    out["edge_fraction_lower95"] = lower_edge/(lower_edge+upper_site) if lower_edge else 0
    adjusted_edge = bounded_lower(edges,.05/40)
    adjusted_site = stats.upper(sum(site),n,.05/40)
    out["edge_fraction_lower95_over20"] = adjusted_edge/(adjusted_edge+adjusted_site) if adjusted_edge else 0
    # One candidate per 64-lane group on every fourth history. Disconnected candidate
    # mass is measured using all lanes. For connected candidates add cut probabilities.
    extra,raw_extra,plain,gains,pruning_gains,small_cuts,unprocessed_cap = [],[],[],[],[],0,[]
    subset,rest,delta_s,delta_r = [],[],[],[]
    for i,r in enumerate(by_id):
        if i%4:
            rest.append(candidate[i])
            delta_r.append(final[i]-candidate[i])
            continue
        cuts = r["cut"]
        connected,connected_raw,full_only,improvements = [],[],[],[]
        for k,left,right,new_left,new_right in cuts:
            if k == 0:
                connected.append(0.);connected_raw.append(0.);full_only.append(0.);improvements.append(0)
                continue
            whole = MISS**k
            pin,pout = MISS**left, MISS**right
            bands = pin+pout-pin*pout
            x,y=MISS**new_left,MISS**new_right
            new=max(whole,x+y-x*y)
            old=max(whole,bands)
            connected.append(new);connected_raw.append(old)
            full_only.append(whole)
            improvements.append(new>whole)
            pruning_gains.append(new>old)
            small_cuts+=1<=k<=6
            unprocessed_cap.append(whole if k>6 else 0.)
        extra.append(mean(connected));raw_extra.append(mean(connected_raw));plain.append(mean(full_only));gains+=improvements
        subset.append(candidate[i]+4*extra[-1])
        delta_s.append(final[i]-subset[-1])
    cut_mean = mean(candidate)+mean(extra)
    cut_se = math.sqrt((len(subset)*statistics.variance(subset)+len(rest)*statistics.variance(rest))/n**2)
    residual_se = math.sqrt((len(delta_s)*statistics.variance(delta_s)+len(delta_r)*statistics.variance(delta_r))/n**2)
    out.update({"cut_histories":len(extra),"candidate_samples_for_cut":4*len(extra),
                "full_cut_connected_part":mean(plain),"raw_two_band_increment":mean(raw_extra)-mean(plain),
                "backbone_increment":mean(extra)-mean(raw_extra),
                "candidate_cuts_improved_by_bands":sum(gains),
                "positive_small_cuts_replayed":small_cuts,"certificates_improved_by_backbone":sum(pruning_gains),
                "sample_remaining_improvement_cap":sum(unprocessed_cap)/(4*len(extra)),
                "cut_certificate":cut_mean,"cut_certificate_se":cut_se,
                "residual_physical_minus_cut":mean(final)-cut_mean,"residual_cluster_se":residual_se,
                "cut_fraction_est":cut_mean/mean(final) if mean(final) else ""})
    # Lower confidence for the certificate uses two union-bound components. The
    # connected correction in any band is at most 1-(1-MISS)^2 when k>0.
    cap = 1-(1-MISS)**2
    lower_cut = bounded_lower(candidate,.025)+cap*bounded_lower([x/cap for x in extra],.025)
    out["cut_certificate_lower95"] = lower_cut
    out["cut_certificate_lower95_over20"] = bounded_lower(candidate,.05/40)+cap*bounded_lower([x/cap for x in extra],.05/40)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("raw",type=Path)
    ap.add_argument("output_folder",type=Path)
    opt=ap.parse_args()
    clusters,hist=load_clusters(opt.raw,opt.output_folder/"annular-cut-probe.backbone.csv")
    verify_replay(clusters,opt.output_folder/"annular-probe.bound.csv")
    summary=[make_summary(*k,clusters[k]) for k in sorted(clusters)]
    log_adjusted = -math.inf
    for rank,entry in enumerate(sorted(summary,key=lambda row: row["halves_log10_fisher_p"])):
        log_adjusted=max(log_adjusted,min(0.,entry["halves_log10_fisher_p"]+math.log10(len(summary)-rank)))
        entry["halves_log10_holm_p"]=log_adjusted
        entry["halves_log10_holm5r_p"]=min(0.,log_adjusted+math.log10(5))
    with (opt.output_folder/"annular-cut-probe.summary.csv").open("w",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(summary[0]),lineterminator="\n")
        writer.writeheader();writer.writerows(summary)
    with (opt.output_folder/"annular-cut-probe.cut.csv").open("w",newline="") as f:
        writer=csv.writer(f,lineterminator="\n")
        writer.writerow(["R","tau","T_over_R2","region","minimum_cut","candidates"])
        for key in sorted(hist):
            for value,n in sorted(hist[key].items()):
                writer.writerow([4,*key,value,n])
    print("verified all old 128-trial blocks and summarized four windows")


if __name__=="__main__":
    main()
