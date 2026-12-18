CXX = clang++
ARCH_FLAG = $(if $(filter arm64 aarch64,$(shell uname -m)),-mcpu=native,-march=native)
CXXFLAGS = -std=c++20 -O3 $(ARCH_FLAG) -Wall -Wextra -Wpedantic
BIN = pilot distance check slab benchmark sampler probe project normalization
TABLE = analysis cost sampler normalization scale extrapolate stability inventory figure audit
export OPENBLAS_NUM_THREADS = 1
export VECLIB_MAXIMUM_THREADS = 1
export OMP_NUM_THREADS = 1

.PHONY: all test sanitize simulate report
all: $(addprefix build/,$(BIN))

build/%: src/%.cpp src/ising.hpp | build
	$(CXX) $(CXXFLAGS) $< -o $@
build:
	mkdir -p build
build/distance build/check: src/ball.hpp
build/slab build/project: src/slab.hpp
build/sampler build/benchmark: src/benchmark.hpp

test: all
	build/check > report/check.txt
	uv run src/verify.py >> report/check.txt
	cat report/check.txt

sanitize:
	mkdir -p build/sanitize
	set -e; for p in $(BIN); do \
	    $(CXX) -std=c++20 -g -O1 -fsanitize=address,undefined -fno-omit-frame-pointer src/$$p.cpp -o build/sanitize/$$p; \
	done
	ISING_BIN=build/sanitize UBSAN_OPTIONS=halt_on_error=1 uv run src/verify.py

# Do not run the simulation for existing files. Remove a run from the data tree
# or use a fresh copy of the unit to repeat an experiment independently.
simulate: all
	set -e; for p in survey benchmark local sampler distance slab replica probe normalization project repeat; do sh src/$$p.sh; done

report:
	set -e; for p in $(TABLE); do uv run src/$$p.py; done
build/repeat: src/normalization.cpp src/ising.hpp | build
	$(CXX) $(CXXFLAGS) -DISING_VALIDATE_MT $< -o $@

# Standalone Ising IV diagnostics. These do not change the original CT data.
.PHONY: six six-report six-sample tetrahedron tetrahedron-report tetrahedron-sample
build/six/measure: six/src/measure.cpp six/src/local.hpp src/ising.hpp
	mkdir -p build/six
	$(CXX) $(CXXFLAGS) $< -o $@
build/six/layer: six/src/layer.cpp six/src/local.hpp src/ising.hpp src/slab.hpp
	mkdir -p build/six
	$(CXX) $(CXXFLAGS) $< -o $@
build/tetrahedron/measure: tetrahedron/src/measure.cpp src/ising.hpp
	mkdir -p build/tetrahedron
	$(CXX) $(CXXFLAGS) $< -o $@
six: build/six/measure build/six/layer
	uv run six/src/check.py
	uv run --no-project python six/src/free.py
six-sample: six
	mkdir -p six/data
	set -e; for i in 0 1; do for mode in sample layer repeat large deep; do sh six/src/$$mode.sh $$i; done; done
	set -e; for i in 2 3; do sh six/src/large.sh $$i; done
six-report:
	uv run six/src/analyze.py
tetrahedron: build/tetrahedron/measure
	uv run tetrahedron/src/check.py
tetrahedron-sample: tetrahedron
	mkdir -p tetrahedron/data
	set -e; for i in 0 1; do sh tetrahedron/src/sample.sh $$i; done
tetrahedron-report:
	uv run tetrahedron/src/analyze.py

# Local throughput and variance profiles. No cloud APIs or deployment.
.PHONY: scale-check scale-sample scale-report
build/six/range: six/src/range.cpp six/src/local.hpp src/ising.hpp size/src/cube.hpp
	mkdir -p build/six
	$(CXX) $(CXXFLAGS) $< -o $@
build/six/compare: six/src/compare.cpp six/src/local.hpp src/ising.hpp
	mkdir -p build/six
	$(CXX) $(CXXFLAGS) $< -o $@
scale-check: build/six/range build/six/compare build/six/measure
	uv run six/src/check_range.py
scale-sample: build/six/range build/six/compare
	mkdir -p six/scale
	sh six/src/compare.sh
	set -e; for i in 0 1; do for mode in range volume depth; do sh six/src/$$mode.sh $$i; done; done
scale-report:
	uv run six/src/budget.py
	uv run --no-project python six/src/audit_budget.py
