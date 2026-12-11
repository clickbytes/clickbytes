# How to apply (each change on its own branch, then a pull request)

SEED (default branch master):
    git checkout -b quantum-generator && git am SEED/0001-*.patch && git push -u origin quantum-generator

THEORY-OF-OBJECTIVITY:
    git checkout -b contributors && git am THEORY-OF-OBJECTIVITY/0001-*.patch && git push -u origin contributors

dessert:
    git checkout -b p13-gauge-meter && git am dessert/0001-*.patch && git push -u origin p13-gauge-meter

time-will-tell: time-will-tell.zip holds the research-boilerplate draft with its own history
(branches main and version/0.1). To keep it next to the current main for review:
    git fetch /path/to/unzipped/time-will-tell version/0.1:boilerplate && git push -u origin boilerplate
