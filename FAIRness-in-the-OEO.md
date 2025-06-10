FAIR is a set of 

> guidelines to improve the Findability, Accessibility, Interoperability, and Reuse of digital assets.

which can be found here: https://www.go-fair.org/fair-principles/

Compliance with these principles improves the interoperability of the OEO with different data artifacts.

We evaluated the OEO and found that it fulfilled the FAIR-criteria as follows:

**F**
- [x] F1. (Meta)data are assigned a globally unique and persistent identifier
	- our IRIs are globally unique and our workflows support persistence (though it can never be 100% guaranteed)
- [x] F2. Data are described with rich metadata (defined by R1 below)
	- OEO provides OEO metadata
- [X] F3. Metadata clearly and explicitly include the identifier of the data they describe
- [x] F4. (Meta)data are registered or indexed in a searchable resource  
	- our data is findable via fairsharing, tib terminology service and similar sources

**A**
- [X] A1. (Meta)data are retrievable by their identifier using a standardised communications protocol
	- OEO uses https 
	- [X] A1.1 The protocol is open, free, and universally implementable
	- [X] A1.2 The protocol allows for an authentication and authorisation procedure, where necessary
- [x] A2. Metadata are accessible, even when the data are no longer available
	- changes in the OEO are transparently tracked with `term trackers` 
	- issues and pull requests persist, even if parts (e.g. classes) are removed/made obsolete in OEO

**I**
- [X] I1. (Meta)data use a formal, accessible, shared, and broadly applicable language for knowledge representation.
	- OEO uses OWL and JSON for Meta-Data, both of which are listed as compliant with these criteria
- [x] I2. (Meta)data use vocabularies that follow FAIR principles (min. F1+A1+I1)
	- OEO uses both BFO and "meta-meta-standards"
	- we still have room for improvement in this area
- [X] I3. (Meta)data include qualified references to other (meta)data
	- object properties and annotation properties in the OEO are specific and well-defined

**R**
- [x] R1. (Meta)data are richly described with a plurality of accurate and relevant attributes
	- [X] R1.1. (Meta)data are released with a clear and accessible data usage license	
		- we provide a dual licence `MIT OR CC0 1.0`
	- [X] R1.2. (Meta)data are associated with detailed provenance
		- our IRIs contain the author
		- `term trackers` and the CHANGELOG contain all relevant changes made to the OEO
		- we use the annotation property `definition source` to provide easy access to the origin of knowledge represented in the OEO
	- [X] R1.3. (Meta)data meet domain-relevant community standards
	    - we use BFO (a common top-level ontology)
	    - we have a guide to contributing and peer-review-systems in place
	    - the OEO is written in owl, which is a standard language for ontologies