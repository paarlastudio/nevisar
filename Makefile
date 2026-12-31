.PHONY: help build sources test clean

help:
	@echo "make build    build the fonts from sources/*.ufo into fonts/"
	@echo "make sources  redraw sources/*.ufo from sources/drawing/*.py"
	@echo "make test     run Google Fonts' checks on fonts/ttf (needs fontspector)"

venv/touchfile: requirements.txt
	test -d venv || python3 -m venv venv
	. venv/bin/activate; pip install -Ur requirements.txt
	touch venv/touchfile

build: venv/touchfile
	. venv/bin/activate; gftools builder sources/config.yaml

sources: venv/touchfile
	. venv/bin/activate; python3 sources/drawing/make_ufo.py

test:
	mkdir -p out/fontspector out/nevisar
	cp fonts/ttf/*.ttf out/nevisar/     # the folder name Google Fonts uses for the family
	fontspector --profile googlefonts -l warn --full-lists --succinct --html out/fontspector/report.html --ghmarkdown out/fontspector/report.md out/nevisar/*.ttf

clean:
	rm -rf venv out
