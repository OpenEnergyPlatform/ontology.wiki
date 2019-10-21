# Best Practice Principles
Based on the book _Building Ontologies with Basic Formal Ontology_ by Robert Arp, Barry Smith and Andrew D. Spear, MIT Press 2015, some best practice principles are derived for the _OpenEnergyOntology_ OEO. The collection is a guideline for OEO developers and reviewers to achieve and maintain a high quality of the ontology.

**The OEO is an ontology of the energy system modelling domaine.** 

## Terminology
### 1. Use domain terminology.
The OEO is an ontology of the energy system modelling domaine. Regarding the selection of terms, stay as close as possible to the usage of actual domain experts. The goal is to achieve maximal consensus within the relevant discipline. 

### 2. Equivocality of terminology
In areas of disciplinary overlap there may occur inconsistencies of terminological usage. In this case, keep track of synonyms to terms in the domain ontology OEO.

### 3. Do not reinvent the wheel. 
There are already plenty of terminologies and ontologies which might be useful for the OEO. Employ them.

### 4. Use singular nouns.

### 5. Avoid acronyms.

### 6. Ensure univocity of terms and relational expressions.

### 7. Focus on the general.
General terms are universals and defined classes. Particulars, which are instances of universals, are to be avoided. 

## Principles for Definitions
### 1. Provide all (nonroot) terms with definitions! 
Provide all (nonroot) terms with definitions! ALL!

### 2. Use Aristotelian definitions. 
An Aristotelian definition is built like that: 

**'S' is a 'G' that 'Ds'**,

where **'S'** (species) ist the term to be defined and **'G'** (genus) is the direct parent term of **'S'** in the ontology. **'D'** (differencia) is the specification, which makes a certain member of **'G'** an **'S'** (difference to other children of **'G'**).


For example a definition for _wind turbine_ which may be an immediate child of _generator_: 
'A _wind turbine_ (**'S'**) is a _generator_ (**'G'**) that _converts the wind's kinetic energy into electrical energy_ (**'D'**).'


### 3. Use simple terms.
Use simpler terms than the term you are defining, the improve the intelligibility of the definition. 

## Principles for taxonomy
### tbc