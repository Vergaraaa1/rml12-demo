# RML 1.2 Mini Demo

This mini-project is an academic proof of concept for a deliberately small
subset of RML 1.2.  It reads CSV logical sources, applies simple RML-like
Turtle mappings, and serializes RDF 1.2-style statements including triple
terms and directional language-tagged strings.

The folder layout is inspired by Morph-KGC's `test/rml-star` style: each test
case lives in its own directory with `data.csv`, `mapping.ttl`, `output.nt`,
and `manifest.json`.

## Run All Tests

From this directory:

```powershell
py run_rml12_tests.py
```

If Python is available as `python` instead:

```powershell
python run_rml12_tests.py
```

## Run One Test

```powershell
py run_rml12_tests.py RML12TC001a
```

## What It Demonstrates

- `rml:AssertedTriplesMap` emits ordinary RDF statements.
- `rml:NonAssertedTriplesMap` can be used as a triple term without asserting
  its base triple.
- `rml:TripleTermMap` creates RDF 1.2 triple terms such as
  `<<( <s> <p> "o" )>>`.
- `rdf:reifies` can point at generated triple terms.
- `rml:reifyingMap` works as a shortcut when both maps use the same CSV source.
- Directional language-tagged strings are serialized as `"text"@en--ltr` or
  `"text"@ar--rtl`.
- Invalid directions, missing language tags, and cyclic triple-term references
  are rejected.

## Supported Subset

The engine supports just enough mapping vocabulary for the tests:

- `rml:TriplesMap`
- `rml:AssertedTriplesMap`
- `rml:NonAssertedTriplesMap`
- `rml:logicalSource`
- `rml:source` / `rml:path`
- CSV logical sources
- `rml:subjectMap`
- `rml:predicateObjectMap`
- `rml:predicate`
- `rml:objectMap`
- `rml:reference`
- `rml:template`
- `rml:constant`
- `rml:termType rml:BlankNode`
- `rml:datatype`
- `rml:language` / `rml:languageMap`
- `rml:direction` / `rml:directionMap`
- `rml:TripleTermMap`
- `rml:tripleTermMap`
- `rml:reifyingMap`
- simple `rml:joinCondition` with one `rml:child` and one `rml:parent`

The initial fixtures only require same-row CSV lookups, but the engine includes
a small join hook for triple-term object maps.

## Intentionally Out Of Scope

- Complete RML or R2RML support.
- General Turtle parsing.  The mappings use one simple triple per line.
- RDFLib serialization of RDF 1.2 triple terms.  The engine uses a small custom
  serializer so the experimental syntax is visible and stable.
- Named graphs, functions, multiple logical source formats, and complex joins.
