# Philosophy of Mathematics Tetralogy Monorepo Makefile
SHELL := /bin/bash
PYTHON := python3
PDFLATEX := pdflatex -interaction=nonstopmode -halt-on-error
SHARED_TEX := $(CURDIR)/shared/latex//:
COVER_DIR ?= build/covers
SITE_DIST ?= /tmp/pom-site-dist
POM_BUS_DIR ?= /mnt/chromeos/GoogleDrive/MyDrive/philosophy-of-mathematics-bus

.PHONY: help bus-check queue-status lint lint-strict redteam-vol2 covers site deploy-site pdf-vol1 pdf-vol2 pdf-vol3 pdf-vol4 \
        m4b-vol1 m4b-vol2 m4b-vol3 m4b-vol4 manifest clean

help:
	@echo "Philosophy of Mathematics Tetralogy Targets:"
	@echo "  make bus-check     - Verify mounted Google Drive Bus (never creates bus root)"
	@echo "  make queue-status  - List pending Drive queue specs & reports (run /runq or /drainq in agy)"
	@echo "  make lint          - Run tetralogy_lint.py (report-only across all 55 units in Vols I-III)"
	@echo "  make lint-strict   - Assert 0 errors and 0 advisory warnings across all 55 units"
	@echo "  make redteam-vol2  - Run Volume II baseline lint & Elephant-Goldfish readiness audit"
	@echo "  make covers        - Generate deterministic SVG/PDF/PNG covers into $(COVER_DIR)/"
	@echo "  make site          - Build static triptych showcase into $(SITE_DIST)/"
	@echo "  make deploy-site   - Build showcase & force-push orphan gh-pages branch"
	@echo "  make pdf-vol{1..4} - Generate cover & compile Royal Octavo Palatino PDF into build/<vol>/"
	@echo "  make m4b-vol{1..4} - Preprocess TTS scripts & build chaptered M4B with cover into dist/"
	@echo "  make manifest      - Generate SHA-256 inventory manifest in build/MANIFEST.sha256"
	@echo "  make clean         - Remove local build/ and dist/ artifacts"

bus-check:
	@if [ ! -d "$(POM_BUS_DIR)/specs" ] || [ ! -d "$(POM_BUS_DIR)/queue" ]; then \
		echo "ERROR: Drive Bus not mounted at $(POM_BUS_DIR). Re-enable 'Share with Linux' in ChromeOS Files."; \
		exit 1; \
	fi
	@echo "Drive Bus verified: $(POM_BUS_DIR)"

queue-status: bus-check
	@echo "=== Pending Work Orders ($(POM_BUS_DIR)/queue/to-agy) ==="
	@ls -1 "$(POM_BUS_DIR)/queue/to-agy" 2>/dev/null || echo "(none)"
	@echo "=== Completed Reports Awaiting Review ($(POM_BUS_DIR)/queue/to-gemini) ==="
	@ls -1 "$(POM_BUS_DIR)/queue/to-gemini" 2>/dev/null || echo "(none)"
	@echo "Run /runq in agy to execute the single lowest-numbered spec, or /drainq to drain all specs sequentially with fail-fast."

lint:
	$(PYTHON) shared/editorial/tetralogy_lint.py --report-only \
		vol1-conjecture/latex \
		vol2-theory-building/manuscript \
		vol2-theory-building/latex \
		vol3-intuition/manuscript \
		vol3-intuition/latex

lint-strict:
	$(PYTHON) shared/editorial/tetralogy_lint.py --strict \
		vol1-conjecture/latex \
		vol2-theory-building/manuscript \
		vol2-theory-building/latex \
		vol3-intuition/manuscript \
		vol3-intuition/latex

redteam-vol2:
	@mkdir -p build/vol2-redteam
	$(PYTHON) shared/editorial/tetralogy_lint.py --report-only \
		--json build/vol2-redteam/vol2_lint_baseline.json \
		vol2-theory-building/manuscript vol2-theory-building/latex
	@echo "Volume II baseline ready for Elephant-Goldfish clean-room audit (see shared/redteam/ELEPHANT_GOLDFISH_PROTOCOL.md)."

covers:
	PYTHONHASHSEED=0 $(PYTHON) shared/covers/build_covers.py --out-dir $(COVER_DIR) --volume all --og-card

site:
	PYTHONHASHSEED=0 $(PYTHON) site/build_site.py --bus-dir "$(POM_BUS_DIR)" --out-dir "$(SITE_DIST)"

deploy-site: site
	@rm -rf /tmp/pom-gh-pages-push
	@cp -a "$(SITE_DIST)" /tmp/pom-gh-pages-push
	@cd /tmp/pom-gh-pages-push && git init -b gh-pages && \
		git config user.name "$$(git -C "$(CURDIR)" config user.name)" && \
		git config user.email "$$(git -C "$(CURDIR)" config user.email)" && \
		git add -A && \
		git commit -m "deploy: publish Philosophy of Mathematics triptych showcase" && \
		git push --force "$$(git -C "$(CURDIR)" remote get-url origin)" gh-pages
	@rm -rf /tmp/pom-gh-pages-push

pdf-vol1:
	PYTHONHASHSEED=0 $(PYTHON) shared/covers/build_covers.py --out-dir $(COVER_DIR) --volume vol1
	@mkdir -p build/vol1-conjecture
	cd vol1-conjecture/latex && TEXINPUTS="$(SHARED_TEX)" $(PDFLATEX) -output-directory=../../build/vol1-conjecture main.tex
	cd vol1-conjecture/latex && TEXINPUTS="$(SHARED_TEX)" $(PDFLATEX) -output-directory=../../build/vol1-conjecture main.tex
	makeindex build/vol1-conjecture/main.idx
	cd vol1-conjecture/latex && TEXINPUTS="$(SHARED_TEX)" $(PDFLATEX) -output-directory=../../build/vol1-conjecture main.tex
	cd vol1-conjecture/latex && TEXINPUTS="$(SHARED_TEX)" $(PDFLATEX) -output-directory=../../build/vol1-conjecture main.tex
	@echo "Built build/vol1-conjecture/main.pdf"

pdf-vol2:
	PYTHONHASHSEED=0 $(PYTHON) shared/covers/build_covers.py --out-dir $(COVER_DIR) --volume vol2
	@mkdir -p build/vol2-theory-building
	cd vol2-theory-building/latex && TEXINPUTS="$(SHARED_TEX)" $(PDFLATEX) -output-directory=../../build/vol2-theory-building main.tex
	cd vol2-theory-building/latex && TEXINPUTS="$(SHARED_TEX)" $(PDFLATEX) -output-directory=../../build/vol2-theory-building main.tex
	makeindex build/vol2-theory-building/main.idx
	cd vol2-theory-building/latex && TEXINPUTS="$(SHARED_TEX)" $(PDFLATEX) -output-directory=../../build/vol2-theory-building main.tex
	cd vol2-theory-building/latex && TEXINPUTS="$(SHARED_TEX)" $(PDFLATEX) -output-directory=../../build/vol2-theory-building main.tex
	@echo "Built build/vol2-theory-building/main.pdf"

pdf-vol3:
	PYTHONHASHSEED=0 $(PYTHON) shared/covers/build_covers.py --out-dir $(COVER_DIR) --volume vol3
	@mkdir -p build/vol3-intuition
	cd vol3-intuition/latex && TEXINPUTS="$(SHARED_TEX)" $(PDFLATEX) -output-directory=../../build/vol3-intuition main.tex
	cd vol3-intuition/latex && TEXINPUTS="$(SHARED_TEX)" $(PDFLATEX) -output-directory=../../build/vol3-intuition main.tex
	makeindex build/vol3-intuition/main.idx
	cd vol3-intuition/latex && TEXINPUTS="$(SHARED_TEX)" $(PDFLATEX) -output-directory=../../build/vol3-intuition main.tex
	cd vol3-intuition/latex && TEXINPUTS="$(SHARED_TEX)" $(PDFLATEX) -output-directory=../../build/vol3-intuition main.tex
	@echo "Built build/vol3-intuition/main.pdf"

pdf-vol4:
	@if [ ! -f vol4-steering/latex/main.tex ]; then \
		echo "vol4-steering/latex/main.tex not yet drafted (Volume IV seeded)."; exit 1; \
	fi
	@mkdir -p build/vol4-steering
	cd vol4-steering/latex && TEXINPUTS="$(SHARED_TEX)" $(PDFLATEX) -output-directory=../../build/vol4-steering main.tex
	cd vol4-steering/latex && TEXINPUTS="$(SHARED_TEX)" $(PDFLATEX) -output-directory=../../build/vol4-steering main.tex
	makeindex build/vol4-steering/main.idx
	cd vol4-steering/latex && TEXINPUTS="$(SHARED_TEX)" $(PDFLATEX) -output-directory=../../build/vol4-steering main.tex
	cd vol4-steering/latex && TEXINPUTS="$(SHARED_TEX)" $(PDFLATEX) -output-directory=../../build/vol4-steering main.tex

m4b-vol1:
	PYTHONHASHSEED=0 $(PYTHON) shared/covers/build_covers.py --out-dir $(COVER_DIR) --volume vol1
	$(PYTHON) shared/audiobook/tts_preprocess.py --input-dir vol1-conjecture/latex --out-dir build/vol1-conjecture/speech_scripts --strict-digits
	$(PYTHON) shared/audiobook/build_m4b.py --scripts-dir build/vol1-conjecture/speech_scripts --work-dir build/vol1-conjecture/audio --out-m4b dist/Conjecture_v1.1.m4b --title "Conjecture: How Unsolved Problems Begin, Endure, and End" --author "James F. Walters" --album "Philosophy of Mathematics, Volume I" --cover $(COVER_DIR)/vol1_cover_1400.png

m4b-vol2:
	PYTHONHASHSEED=0 $(PYTHON) shared/covers/build_covers.py --out-dir $(COVER_DIR) --volume vol2
	$(PYTHON) shared/audiobook/tts_preprocess.py --input-dir vol2-theory-building/latex --out-dir build/vol2-theory-building/speech_scripts --strict-digits
	$(PYTHON) shared/audiobook/build_m4b.py --scripts-dir build/vol2-theory-building/speech_scripts --work-dir build/vol2-theory-building/audio --out-m4b dist/Theory_Building_v1.2.m4b --title "Theory Building" --author "James F. Walters" --album "Philosophy of Mathematics, Volume II" --cover $(COVER_DIR)/vol2_cover_1400.png

m4b-vol3:
	PYTHONHASHSEED=0 $(PYTHON) shared/covers/build_covers.py --out-dir $(COVER_DIR) --volume vol3
	$(PYTHON) shared/audiobook/tts_preprocess.py --input-dir vol3-intuition/latex --out-dir build/vol3-intuition/speech_scripts --strict-digits
	$(PYTHON) shared/audiobook/build_m4b.py --scripts-dir build/vol3-intuition/speech_scripts --work-dir build/vol3-intuition/audio --out-m4b dist/Intuition_v1.2.m4b --title "Intuition" --author "James F. Walters" --album "Philosophy of Mathematics, Volume III" --cover $(COVER_DIR)/vol3_cover_1400.png

m4b-vol4:
	$(PYTHON) shared/audiobook/tts_preprocess.py --input-dir vol4-steering/manuscript --out-dir build/vol4-steering/speech_scripts --strict-digits
	$(PYTHON) shared/audiobook/build_m4b.py --scripts-dir build/vol4-steering/speech_scripts --work-dir build/vol4-steering/audio --out-m4b dist/Steering_v1.m4b --title "Steering" --album "Steering"

manifest:
	@mkdir -p build
	@find .agents .github shared site vol1-conjecture vol2-theory-building vol3-intuition vol4-steering README.md Makefile .gitignore -type f | sort | xargs sha256sum > build/MANIFEST.sha256
	@echo "Wrote $$(wc -l < build/MANIFEST.sha256) checksums to build/MANIFEST.sha256"

clean:
	rm -rf build dist
