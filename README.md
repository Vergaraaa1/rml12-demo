# RML 1.2 Mini Demo

This mini-project targets specific constructs introduced by RML 1.2, especially
triple terms, reifying triples with `rdf:reifies`, default asserted
`rml:TriplesMap` mappings, non-asserted triples maps, directional
language-tagged strings, and validation rules for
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


## Run One Test

```powershell
py run_rml12_tests.py RML12TC001a
```

## Test cases

The following table summarizes the ten initial RML 1.2 test cases included in this proof of concept. The structure follows the style of existing RML-related test case descriptions, listing the test identifier, the behavior being tested, the RML 1.2 construct involved, and the expected outcome.

| Test case | Description | RML 1.2 construct | Expected result |
|---|---|---|---|
| `RML12TC001a` | Generates an asserted base triple and reifies it using an explicit `rdf:reifies` predicate-object map. | `rml:TriplesMap`, `rml:TripleTermMap`, `rml:tripleTermMap` | Emits both the asserted score triple and the reification triple. |
| `RML12TC002a` | Generates a non-asserted base triple that is only used as a triple term. | `rml:NonAssertedTriplesMap`, `rml:TripleTermMap` | Emits the reification triple, but does not assert the base score triple. |
| `RML12TC003a` | Uses `rml:reifyingMap` as a shortcut for producing a reifying triple. | `rml:reifyingMap` | Emits the asserted score triple and the generated `rdf:reifies` statement. |
| `RML12TC004a` | Generates a directional language-tagged string with a fixed language and left-to-right direction. | `rml:language`, `rml:direction` | Emits a literal serialized as `"Hello"@en--ltr`. |
| `RML12TC005a` | Generates a directional language-tagged string using language and direction maps. | `rml:languageMap`, `rml:directionMap` | Emits a literal serialized as `"مرحبا"@ar--rtl`. |
| `RML12TC006a` | Tests an invalid direction value. | `rml:direction` validation | Raises an expected error because the direction is neither `ltr` nor `rtl`. |
| `RML12TC007a` | Tests a direction value without an associated language tag. | `rml:direction` / `rml:language` validation | Raises an expected error because directional literals require a language tag. |
| `RML12TC008a` | Tests a cyclic dependency between triple-term maps. | `rml:tripleTermMap` acyclicity validation | Raises an expected error before materialization. |
| `RML12TC009a` | Tests a triple-term map pointing to a triples map with no predicate-object maps. | `rml:TripleTermMap` empty target behavior | Generates no triple term and therefore no output statement. |
| `RML12TC010a` | Tests a nested triple term map where one generated triple term contains another triple term as its object. | `rml:TripleTermMap` nested object behavior | Emits the inner score triple, the outer review-about triple, and a reification triple for the outer triple term. |

## What It Demonstrates

- `rml:TriplesMap` emits ordinary asserted RDF statements by default.
- `rml:NonAssertedTriplesMap` can be used as a triple term without asserting
  its base triple.
- `rml:TripleTermMap` creates RDF 1.2 triple terms such as
  `<<( <s> <p> "o" )>>`.
- Nested `rml:TripleTermMap` references can create triple terms whose object is
  another triple term.
- `rdf:reifies` can point at generated triple terms.
- `rml:reifyingMap` works as a shortcut when both maps use the same CSV source.
- Directional language-tagged strings are serialized as `"text"@en--ltr` or
  `"text"@ar--rtl`.
- Invalid directions, missing language tags, and cyclic triple-term references
  are rejected.

## Supported Subset

The engine supports just enough mapping vocabulary for the tests:

- `rml:TriplesMap`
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
