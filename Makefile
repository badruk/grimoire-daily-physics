CARGO_TARGET_DIR ?= target
export CARGO_TARGET_DIR

CARGO := $(shell command -v cargo 2>/dev/null || echo $(HOME)/.cargo/bin/cargo)
WASM := $(CARGO_TARGET_DIR)/wasm32-unknown-unknown/release/grimoire_daily_physics.wasm

.PHONY: build package test check recheck headless

build:
	$(CARGO) build --release --target wasm32-unknown-unknown

package: build
	cp $(WASM) daily-physics.bin
	python3 tools/package.py

test:
	python3 tools/recheck.py
	$(CARGO) test

check:
	python3 tools/package.py --check

# Compute every result of data/*.txt again from its `c` lines
recheck:
	python3 tools/recheck.py

# Run the package in Grimoire's headless runner (GRIMOIRE_SRC, default ../grimoire-scribe, needs
# `make headless` built there); screenshots land in $(CARGO_TARGET_DIR)/shots
headless: package
	sh tools/headless.sh daily
	sh tools/headless.sh daily-classic
