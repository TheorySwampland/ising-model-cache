#pragma once

#include <array>
#include <cmath>
#include <cstddef>
#include <stdexcept>
#include <vector>

namespace rotor_static {

// Conditional on the Ising signs, the positive half-circle amplitudes are
// independent uniform grid samples. Each of the two outgoing jumps at i has
// physical rate speed[i] * m^2. Gamma here is the full bracket rate.
inline std::array<double, 12> measure(const std::vector<double>& a,
                                      const std::vector<int>& spin,
                                      const std::vector<double>& speed, int m) {
    if (a.size() != spin.size() || a.size() != speed.size() || m < 2 || m % 2 != 0)
        throw std::invalid_argument("inconsistent rotor arrays or odd angular grid");

    const int half = m / 2;
    const double pi = std::acos(-1.0);
    const double amplitude = half * std::sin(pi / m);
    std::vector<double> x(m);
    double variance = 0, third = 0, fourth = 0;
    for (int j = 0; j < half; ++j) {
        x[j] = amplitude * std::sin(2 * pi * (j + 0.5) / m);
        x[j + half] = -x[j];
        const double centered = x[j] - 1;  // The positive half-grid has exact mean one.
        const double square = centered * centered;
        variance += square;
        third += square * centered;
        fourth += square * square;
    }
    variance /= half;
    third /= half;
    const double fourth_cumulant = fourth / half - 3 * variance * variance;

    std::vector<std::array<double, 2>> step(half);
    std::vector<double> local_bracket(half);
    double mean_local = 0, var_local = 0;
    for (int j = 0; j < half; ++j) {
        step[j] = {x[(j + m - 1) % m] - x[j], x[j + 1] - x[j]};
        local_bracket[j] = step[j][0] * step[j][0] + step[j][1] * step[j][1];
        mean_local += local_bracket[j];
    }
    mean_local /= half;
    for (double value : local_bracket) var_local += (value - mean_local) * (value - mean_local);
    var_local /= half;

    double y = 0, sum2 = 0, sum3 = 0, sum4 = 0;
    for (std::size_t i = 0; i < a.size(); ++i) {
        if ((spin[i] != -1 && spin[i] != 1) || !std::isfinite(a[i]) ||
            !std::isfinite(speed[i]) || speed[i] < 0)
            throw std::invalid_argument("invalid rotor coefficient, sign or speed");
        const double c = a[i] * spin[i];
        const double square = c * c;
        y += c;
        sum2 += square;
        sum3 += square * c;
        sum4 += square * square;
    }
    // The last argument is the fourth central moment of the independent remainder.
    auto raw4 = [](double mean, double var, double cumul3, double central4) {
        const double mean2 = mean * mean;
        return mean2 * (mean2 + 6 * var) + 4 * mean * cumul3 + central4;
    };
    const double hard2 = y * y;
    const double all_var = variance * sum2;
    const double z2 = hard2 + all_var;
    const double z4 = raw4(y, all_var, third * sum3, fourth_cumulant * sum4 + 3 * all_var * all_var);

    double g2 = 0, var_g2 = 0, g32 = 0, g33 = 0;
    double lead2 = 0, lead4 = 0, jump4 = 0, mid_jump4 = 0;
    for (std::size_t i = 0; i < a.size(); ++i) {
        if (a[i] == 0) continue;
        const double c = a[i] * spin[i];
        const double square = c * c;
        const double site_rate = speed[i] * m * m;
        const double local_scale = site_rate * square;
        g2 += local_scale * mean_local;
        var_g2 += local_scale * local_scale * var_local;

        // Once the jumping angle is fixed, the other sites supply exactly
        // these centered moments, both before the jump and at its midpoint.
        const double var = variance * (sum2 - square);
        const double cumul3 = third * (sum3 - square * c);
        const double central4 = fourth_cumulant * (sum4 - square * square) + 3 * var * var;
        const double rate_weight = site_rate / half;
        for (int j = 0; j < half; ++j) {
            const double mean = y + c * (x[j] - 1);
            const double pre2 = mean * mean + var;
            const double pre4 = raw4(mean, var, cumul3, central4);
            const double angle_weight = rate_weight * square * local_bracket[j];
            lead2 += angle_weight * pre2;
            lead4 += angle_weight * pre4;
            for (double direction : step[j]) {
                const double delta = c * direction;
                const double delta2 = delta * delta;
                const double delta4 = delta2 * delta2;
                const double mid = mean + 0.5 * delta;
                const double mid2 = mid * mid + var;
                const double mid4 = raw4(mid, var, cumul3, central4);
                // Delta(Z^3) = delta * (3 * Z_mid^2 + delta^2 / 4).
                g32 += rate_weight * delta2 * (3 * mid2 + 0.25 * delta2);
                g33 += rate_weight * delta2 * (9 * mid4 + 1.5 * mid2 * delta2 + delta4 / 16);
                jump4 += rate_weight * delta4;
                mid_jump4 += rate_weight * delta4 * mid2;
            }
        }
    }
    return {hard2, hard2 * hard2, z2, z4, g2, g2 * g2 + var_g2, g32, g33,
            lead2, lead4, jump4, mid_jump4};
}

}  // namespace rotor_static
