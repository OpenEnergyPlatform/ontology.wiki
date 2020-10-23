The main file oeo.omn of the OEO imports several modules. They are separated into "edits" and "imports".

# Edits Modules
These modules are the primary editable files in which the OEO is developed. They contain OEO-specific classes.
* **oeo-model:** covers entities for models, assumptions, parameters, data, software and all the processes that transform these, including model execution and data transformation.
* **oeo-physical:** covers all those aspects of the world that are relevant for the energy systems domain, including physical entities such as generators, power lines, technologies, hardware, portions of matter; attributes of those, such as the energy they carry or release, whether they can be a pollutant, or their origins; representational transformations into maps and measures, such as coordinates, units, quantities; and the processes that modify the physical entities, such as energy production.
* **oeo-social:** covers entities that relate to people and the social, organisational and economic environment in which energy is produced and consumed, including sector, organisation, and various roles.
* **oeo-shared:** covers entities and relations needed in all of the modules above to prevent them getting implemented multiple times.

# Imports Modules
These modules are external ontologies or subsets of external ontologies imported in the OEO to improve compatability with other ontologies and to not "re-invent the wheel". For more information see [this wiki article](use-of-external-ontologies).
* **iao-annotation-module.owl:** a subset of the information artifact ontology containing all its annotation properties
* **iao-module.owl:** a subset of the information artifact ontology containing classes to describe information artifacts
* **iao-minimal-module.owl:** a subset of iao-module.owl containing just the most important classes
* **ro-module.owl:** a subset of the relationship ontology containing relations relevant for the OEO
* **uo-module.owl:** the unit ontology containing classes to describe units  