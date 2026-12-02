# Domain: software-docs

**Status: an idea, not started.**

The same method, applied to software: claims in documentation, READMEs, changelogs, API references and security notes, checked against the source code and its tests at a fixed commit.

| Mihenk term | Here |
|---|---|
| source | documentation, at a version |
| target | the code base and its test suite, at a commit |
| location | file, line, function or test name |
| companion data | for example test results or coverage data, the way lean-math uses main-path data |

Statement, assumption and exposition fidelity carry over: does the documented behaviour match the code, are its preconditions stated, do longer guides describe the code correctly. The data format in [schema/](../../schema/) does not change. A domain plugin for the checker would go in `scripts/plugins/software_docs.py`.
