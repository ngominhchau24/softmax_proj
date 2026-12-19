# Simulation flow, run from sim/. Same organisation as risc_v milestone3/10_sim:
# compile.f = rtl.f + tb.f + testcase.f, and testname is the top module to run.
#
#   make                                    clean, compile, run tb_smx_exp2 at P=8 N_SEG=8
#   make testname=tb_smx_exp2 N_SEG=16      same, for another test or parameter
#   make regress                            compile, run every PS x N_SEGS combination
#   make regress PS="4 8 16" N_SEGS=8       sweep P instead of N_SEG
#   make dv                                 compile, run the whole DV suite, then the mutation check
#   make dv MUTATE=0                        the DV suite only, without the mutation check
#   make mutate                             the mutation check only (tb/dv/mutate.py)
#   make run testname=tb_smx_dv_random SEED=7   another seed: new vectors, +SEED=7 to the bench
#   make run testname=tb_smx_dv_proto VCD=1     DV tests only: dump the DUT ports to wave/<run>.vcd
#   make dvview testname=tb_smx_dv_proto        DV tests only: run, then open the wave in the GUI
#   make run WAVE=1                         run without recompiling, log wave/<run>.wlf
#   make dump                               compile, open the GUI with main_wave.do
#   make view                               compile, run with wave logging, open the .wlf
#   make clean
#
# A test passes only if its log contains "TB_RESULT: PASS".
# Every testbench declares parameters P and N_SEG and takes plusarg +VECDIR=<dir>.
# Every model/gen_vectors.py subcommand takes --p, --n-seg, --seed and --out.
# Run one job at a time per checkout: all of them share sim/work.
# The tools can be overridden from the environment, e.g. export vlog=/path/to/vlog.exe
# setup.sh does that. Under WSL the Windows tools do not find their own install folder, so they
# neither copy the default modelsim.ini nor resolve $$MODEL_TECH in it. setup.sh then sets
# SMX_MODELSIM_INI and SMX_MODELSIM_ROOT, and build writes modelsim.ini here with absolute paths.

testname ?= tb_smx_exp2
P        ?= 8
N_SEG    ?= 8
PS       ?= 8
N_SEGS   ?= 4 8 16
WAVE     ?= 0
REGEN    ?= 0
SEED     ?= 1
VCD      ?= 0
DV_TESTS ?= tb_smx_dv_sanity tb_smx_dv_ver02 tb_smx_dv_proto tb_smx_dv_latency tb_smx_dv_reg tb_smx_dv_random tb_smx_dv_corner
# compile.f by default; make mutate points it at sim/mut/<mutant>/compile.f
COMPILE_F ?= compile.f
# appended to the run name, so a mutant's logs do not overwrite the real ones
LOGTAG   ?=

vlib ?= vlib
vmap ?= vmap
vlog ?= vlog
vsim ?= vsim

# model/softmax_ref.py needs numpy
PYTHON ?= $(if $(wildcard $(HOME)/venvs/ml/bin/python),$(HOME)/venvs/ml/bin/python,python3)

TESTNAME := $(testname)
BLOCK    := $(patsubst tb_smx_%,%,$(TESTNAME))
# SEED = 1 keeps the plain names; another seed gets its own vectors and log
SEEDTAG  := $(if $(filter-out 1,$(SEED)),_s$(SEED))
VECDIR   := ../tb/vectors/smx_$(BLOCK)/p$(P)_n$(N_SEG)$(SEEDTAG)
RUN      := $(TESTNAME)_p$(P)_n$(N_SEG)$(SEEDTAG)$(LOGTAG)
SIMARGS  := -gP=$(P) -gN_SEG=$(N_SEG) work.$(TESTNAME) +VECDIR=$(VECDIR) +SEED=$(SEED)

# VCD=1: the DV environment dumps the DUT ports to wave/<run>.vcd (docs/report/tools/dv_waves.py)
ifeq ($(VCD),1)
  SIMARGS += +VCD=wave/$(RUN).vcd
endif

# Logging every signal over 1.2M+ vectors makes a large .wlf, so plain runs log nothing
ifeq ($(WAVE),1)
  ACC     := -voptargs="+acc"
  LOG_CMD := log -r /*;
endif

.PHONY: all build vectors run regress dv mutate dvview dump view clean

all: clean build run

build:
	mkdir -p log
	mkdir -p wave
	$(vlib) work
	@if [ -n "$(SMX_MODELSIM_INI)" ]; then \
	  echo "writing modelsim.ini from $(SMX_MODELSIM_INI), libraries under $(SMX_MODELSIM_ROOT)"; \
	  sed 's|\$$MODEL_TECH/\.\.|$(SMX_MODELSIM_ROOT)|g' "$(SMX_MODELSIM_INI)" > modelsim.ini; \
	fi
	$(vmap) work work
	$(vlog) -f $(COMPILE_F)

# gen_vectors.py writes .done last, so an interrupted run is regenerated.
# Blocks without arithmetic have no model/vec_<block>.py and need no vectors.
vectors:
	@if [ "$(BLOCK)" = exp2 ] || [ -f ../model/vec_$(BLOCK).py ]; then \
	  if [ "$(REGEN)" = 1 ] || [ ! -f $(VECDIR)/.done ]; then \
	    $(PYTHON) ../model/gen_vectors.py $(BLOCK) --p $(P) --n-seg $(N_SEG) --seed $(SEED) --out $(VECDIR); \
	  fi; \
	fi

run: vectors
	mkdir -p log
	mkdir -p wave
	$(vsim) -c -l log/$(RUN).log -wlf wave/$(RUN).wlf $(ACC) $(SIMARGS) -do "$(LOG_CMD) run -all; quit -f"
	ln -sf ./log/$(RUN).log sim.log
	@grep -q "TB_RESULT: PASS" log/$(RUN).log

regress: build
	@fail=0; for p in $(PS); do for n in $(N_SEGS); do \
	  $(MAKE) --no-print-directory run P=$$p N_SEG=$$n || fail=1; \
	done; done; \
	if [ $$fail = 0 ]; then echo "ALL PASS: $(TESTNAME) P = $(PS) N_SEG = $(N_SEGS)"; \
	else echo "SOME FAILED, see sim/log/"; exit 1; fi

# The DV suite (tb/dv/README.md): compile once, run every test of DV_TESTS, list the verdicts,
# then, if they all pass, the mutation check (make mutate, below). MUTATE=0 skips the mutation
# check: about 35 s instead of about 10 min at P = N_SEG = 8.
MUTATE   ?= 1

dv: build
	@fail=0; for t in $(DV_TESTS); do \
	  $(MAKE) --no-print-directory run testname=$$t || fail=1; \
	done; \
	echo; echo "DV suite P=$(P) N_SEG=$(N_SEG) SEED=$(SEED):"; \
	for t in $(DV_TESTS); do \
	  grep -h "TB_RESULT" log/$${t}_p$(P)_n$(N_SEG)$(SEEDTAG).log || echo "TB_RESULT: MISSING $$t"; \
	done; \
	if [ $$fail != 0 ]; then echo "DV SOME FAILED, see sim/log/"; exit 1; fi; \
	if [ "$(MUTATE)" = 1 ]; then \
	  echo; echo "Mutation check (MUTATE=0 to skip): DV tests that FAIL on each mutant"; \
	  $(MAKE) --no-print-directory mutate || { echo "DV FAILED: a mutant was not caught, see sim/mut/summary.txt"; exit 1; }; \
	fi; \
	echo "DV ALL PASS"

# Mutation check of the DV suite (tb/dv/README.md): for every mutant in tb/dv/mutate.py, compile
# the RTL with that one bug (a copy under sim/mut/, rtl/ is not touched) and run every DV test.
# A mutant is caught when at least one test prints "TB_RESULT: FAIL". A test with no verdict
# (crash, elaboration error) does not count as a catch. Prints a table and sim/mut/summary.txt,
# fails if a mutant is missed, and recompiles the clean RTL at the end.
#   make mutate                          all mutants, P = 8, N_SEG = 8
#   make mutate MUTANTS="rcp_msb"        one mutant
MUTANTS  ?= $(shell $(PYTHON) ../tb/dv/mutate.py --list)

mutate:
	@rm -rf mut; mkdir -p mut log; \
	missed=""; ncaught=0; ntotal=0; \
	printf "%-18s %s\n" "mutant" "caught by (DV tests that FAIL)" > mut/summary.txt; \
	for m in $(MUTANTS); do \
	  ntotal=$$((ntotal + 1)); \
	  $(PYTHON) ../tb/dv/mutate.py $$m mut/$$m > /dev/null || exit 1; \
	  if ! $(MAKE) --no-print-directory build COMPILE_F=mut/$$m/compile.f > mut/$$m/build.log 2>&1; then \
	    echo "$$m: compile error, see sim/mut/$$m/build.log"; exit 1; \
	  fi; \
	  by=""; nover=""; \
	  for t in $(DV_TESTS); do \
	    $(MAKE) --no-print-directory run testname=$$t LOGTAG=_mut_$$m > mut/$$m/$$t.out 2>&1; \
	    lg=log/$${t}_p$(P)_n$(N_SEG)$(SEEDTAG)_mut_$$m.log; \
	    if grep -q "TB_RESULT: FAIL" $$lg 2>/dev/null; then by="$$by $${t#tb_smx_dv_}"; \
	    elif ! grep -q "TB_RESULT: PASS" $$lg 2>/dev/null; then nover="$$nover $${t#tb_smx_dv_}"; fi; \
	  done; \
	  if [ -n "$$by" ]; then ncaught=$$((ncaught + 1)); line="$$by"; else missed="$$missed $$m"; line=" MISSED"; fi; \
	  if [ -n "$$nover" ]; then line="$$line   (no verdict:$$nover)"; fi; \
	  printf "%-18s%s\n" $$m "$$line" | tee -a mut/summary.txt; \
	done; \
	$(MAKE) --no-print-directory build > mut/build_clean.log 2>&1 || { echo "recompiling the clean RTL failed"; exit 1; }; \
	echo "MUTATION P=$(P) N_SEG=$(N_SEG) SEED=$(SEED): $$ncaught / $$ntotal mutants caught" | tee -a mut/summary.txt; \
	if [ -n "$$missed" ]; then echo "MISSED:$$missed"; exit 1; fi

# Wave of one DV test: log only the DUT ports and the checker (small .wlf), open it with wave_dv.do.
# Compile first (make build). The GUI stays open until you close it.
dvview:
	$(MAKE) --no-print-directory run ACC='-voptargs="+acc"' \
	  LOG_CMD='log /$(TESTNAME)/env/*; log /$(TESTNAME)/env/dut/u_dv_chk/*;'
	$(vsim) -view wave/$(RUN).wlf -do "set TOP $(TESTNAME); do wave_dv.do"

dump: build vectors
	$(vsim) -gui -voptargs="+acc" $(SIMARGS) -do "do main_wave.do"

view: WAVE := 1
view: ACC := -voptargs="+acc"
view: LOG_CMD := log -r /*;
view: build run
	$(vsim) -view wave/$(RUN).wlf -do "do main_wave.do"

clean:
	@echo "Makefile cleaning"
	rm -rf work
	rm -rf wave
	rm -rf *ini
	rm -rf *log
	rm -rf *.wlf
	rm -rf transcript
