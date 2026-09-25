# Introduction

If terms are not longer needed or replaced by new terms in the OEO, they can be made obsolete / set to deprecated.
To make this consistent, the following process should be used.

Protege provides a "Deprecate entity..." functionality, which should not be used because it removes most of the annotations including term tracker annotation.

# Making terms obsolete

The following steps should be implemented manually to make a term obsolete:
- Add `owl:deprecated true`
- Add "obsolete " as prefix to label
- Add `rdfs:comment` with the cause for making obsolete
- Add new entry to term tracker annotation
- Add `rdfs:seeAlso`, if there is a new term replacing the old one.

# Sources 

The OBO foundry describes procedures for obsoleting terms, which are not implemented directly in the OEO, but were used as inspiration for the OEO process and might be interesting for more details:
- [OBO principle 19](https://obofoundry.org/principles/fp-019-term-stability.html) 
- [OBO HowTo](https://oboacademy.github.io/obook/howto/obsolete-term/) for "Obsoleting an Existing Ontology Term".

An example of making terms obsolete in the OEO can be found here: [Issue 2303](https://github.com/OpenEnergyPlatform/ontology/pull/2303)