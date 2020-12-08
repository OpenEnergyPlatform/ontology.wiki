The oeo re-uses other ontologies to support compatability between different ontologies as well as to avoid "re-inventing the wheel". External ontologies can either be used in parallel to the oeo, get imported by the oeo or be in the phase of discussion if and how we want to use them.
An important role plays the bfo upper ontology that structures all our classes into a bigger world view. External ontologies that also use bfo can be imported as-is. All others have to be looked at to decide which superclasses of the bfo are the best fit for the classes that get imported.

## imported ontologies
- **Information Artifact Ontology (IAO):** This ontology provides classes to describe information artifacts as well as useful annotation properties. It does not use bfo and got classified by us as generically dependent continuant classes. It gets imported through the iao-module.
- **Relationship Ontology (RO):** This ontology provides useful annotations. A subset of it got imported into the oeo though the ro-module.
- **Unit Ontology (UO):** This ontology describes units. It does not use the bfo so we decided to classify the unit class and it's subclasses as generically dependent continuants. It gets imported through the uo-module.
- **OBO Metadata Ontology (OMO):** An ontology that incorporates the metadata (e.g. annotation property types) that was previously included in the IAO. It gets imported directly and not through a module.

## ontologies used in parallel
- **GAZ:** This ontology provides a lot of geographic locations like different states, federal states and regions. It is a large ontology and doesn't use bfo. Because of it's size we decided to not import this ontology, but use it as another namespace when using the oeo, if the classes of GAZ are needed.

## ontologies in discussion 
- **Financial Industry Business Ontology (FIBO):** This ontology provides an extensive amount of classes to describe economic terms. It does not use the bfo and has more terms than we need, so we are currently working on creating an excel sheet with the needed classes, definitions and potential oeo superclasses.
- **Modern Science Ontology (ModSci):** This ontology describes the modern sciences and related terms. It does not implement bfo and is currently discussed ([#194](https://github.com/OpenEnergyPlatform/ontology/issues/194)).


## other ontologies
- **enArgus Ontology:** This ontology defines terms about the energy domain in German language. It can be used as a knowledge source as it is close to our domain, but not imported because it is protected and in German.
- **Ontology for Dataset Quality Information (daQ):** This ontology describes quality criteria for datasets. The issue ([#16](https://github.com/OpenEnergyPlatform/ontology/issues/16)) got closed until someone has a relevant use case where this ontology would be of help.
