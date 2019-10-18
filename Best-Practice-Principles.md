# Best Practice Principles
Based on the book _Building Ontologies with Basic Formal Ontology_ by Robert Arp, Barry Smith and Andrew D. Spear, MIT Press 2015, some best practice principles are derived for the OEO. The collection is a guideline for OEO developers and reviewers to achieve and maintain a high quality of the ontology.
## Principles for Definitions
### 1. Provide all (nonroot) terms with definitions! 
### 2. Use Aristotelian definitions. 
An Aristotelian definition is built like that: 

**'S' is a 'G' that 'Ds'**,

where **'S'** ist the term to be defined and **'G'** is the direkt parent term of **'S'** in the ontology. **'D'** is the specification, which makes a members of **'G'** an **'S'**.

For example a definition for 'wind turbine' which may be an immediate child of 'generator': _A wind turbine (**'S'**) is a generator (**'G'**) that converts the wind's kinetic energy into electrical energy (**'D'**)._

### 3. Use simple terms.
Use simpler terms than the term you are defining, the improve the intelligibility of the definition. 