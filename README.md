# RML 1.2 Mini Demo

This mini-project targets specific constructs introduced by RML 1.2, especially
triple terms, reifying triples with `rdf:reifies`, asserted and non-asserted
triples maps, directional language-tagged strings, and validation rules for
these features.  It reads CSV logical sources, applies simple RML-like Turtle
mappings, and serializes RDF 1.2-style statements.

The folder layout follows the general organization of RML-star test cases:
each test case lives in its own directory with `data.csv`, `mapping.ttl`,
`output.nt`, and `manifest.json`.  See the RML-star test-case reference:
https://doi.org/10.5281/zenodo.6518802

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

## Test Cases

| Test case | Type | Description | Expected result |
| --- | --- | --- | --- |
| `RML12TC001a` | Positive | Asserted base triple plus explicit `rdf:reifies` triple-term object. | Emits the asserted score triple and the reification triple. |
| `RML12TC002a` | Positive | Non-asserted base triple used only through a `rml:TripleTermMap`. | Emits only the reification triple; the base score triple is not asserted. |
| `RML12TC003a` | Positive | `rml:reifyingMap` shortcut on a map sharing the same logical source. | Emits the asserted score triple and generated `rdf:reifies` statement. |
| `RML12TC004a` | Positive | Directional language-tagged string with fixed `rml:language "en"` and `rml:direction "ltr"`. | Emits a literal serialized as `"Hello"@en--ltr`. |
| `RML12TC005a` | Positive | Directional language-tagged string using `rml:languageMap` and `rml:directionMap`. | Emits a literal serialized as `"مرحبا"@ar--rtl`. |
| `RML12TC006a` | Expected error | Invalid `rml:direction` value. | Fails validation because the direction is neither `ltr` nor `rtl`. |
| `RML12TC007a` | Expected error | Direction is present without a language tag or language map. | Fails validation because directional literals require language. |
| `RML12TC008a` | Expected error | Cycle in the `rml:tripleTermMap` reference graph. | Fails validation before materialization. |
| `RML12TC009a` | Positive edge case | `rml:TripleTermMap` points to a triples map with no predicate-object maps. | Generates no triple term and therefore no output statement. |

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
