## Annotation Properties

In OWL, Annotation Properties are _non-logical properties_ that connect individuals, classes, ObjectProperty, other annotation properties etc with other object or with literal values. Technically, it connects the IRI of these entities.

The non-logical aspect means they are ignored for reasoning purposes. <br>
They are primarily used for metadata: labels, definitions, synonyms, attribution, notes and comments, etc.

## Annotation Properties in the OEO

### Alternative Term

In the OEO, we don't follow the definition strictly. We use _alternative term_ for synonyms and ambiguous terms as well. <br>
See: [Handling-ambiguous-terms](https://github.com/OpenEnergyPlatform/ontology/wiki/Handling-ambiguous-terms)

### Mathematical Expression

It describes the class with a mathematical formula in LaTeX syntax. <br>
We decided to use **CamelCase** for all variables in the expression.
Underscores and backslashes must be avoided.

Example: `"GrossNationalElectricityConsumption = GrossElectricityGeneration + ElectricityImports - ElectricityExports"`

See: [#987](https://github.com/OpenEnergyPlatform/ontology/issues/987)