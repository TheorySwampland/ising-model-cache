CXX=clang++
CXXFLAGS=-std=c++20 -O3 -Wall -Wextra -Wpedantic $(if $(filter arm64 aarch64,$(shell uname -m)),-mcpu=native,-march=native)
.DEFAULT_GOAL := all
build/%: src/%.cpp src/cube.hpp ../src/ising.hpp | build
	$(CXX) $(CXXFLAGS) $< -o $@
build:
	mkdir -p build
build/measure: src/panel.hpp
build/check: src/panel.hpp
.PHONY: all test sample report sanitize
all: build/measure build/warm build/check
test: build/check
	build/check > report/check.txt
	cat report/check.txt
sample: build/measure build/warm
	sh src/profile.sh a
	sh src/profile.sh b
	sh src/reference.sh
report:
	uv run src/estimate.py
	uv run src/window.py
	uv run src/plot.py
	uv run src/audit.py
sanitize: | build
	$(CXX) -O1 -std=c++20 -g -fsanitize=address,undefined -fno-omit-frame-pointer src/check.cpp -o build/asan
	UBSAN_OPTIONS=halt_on_error=1 build/asan
