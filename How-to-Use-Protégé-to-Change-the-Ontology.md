When an issue is discussed and a conclusion reached, it's time for the implementation. Follow the [CONTRIBUTING.md](https://github.com/OpenEnergyPlatform/ontology/blob/dev/CONTRIBUTING.md) to get git set up to implement the changes. This article expands on step 3, implementing the changes.

## 1. Choose the Right Ontology Module File
The OEO is structured in several modules with different scopes. If you just change existing classes, find out in which module they are created (please don't confuse with files were they were just imported) and change them there. In most cases please don't make the changes in the oeo.omn file. Most classes there were created in another module and just imported here. 

If you add new classes add them in the file that's most appropriate for your topic:
- **oeo.omn**: Change this file if your concepts combine two or more modules and therefore can't be classified in any of the other modules. This should only be the case with object properties that link concepts from different modules together.
- **oeo-physical.omn**: Change this file if your concepts concern the "physical world of energy systems modeling" like artificial objects or portion of matter.
- **oeo-model.omn**: Change this file if your concepts concern models, studies or other aspects of modeling and documents.
- **oeo-social.omn**: Change this file if your concepts concern social aspects like sectors, persons or organisations.
- **oeo-shared.omn**: Change this file if your concepts are needed in two or more other modules and should therefore be included in all of them.

Please don't hesitate to ask in your issue where to implement your changes.

![ontology modules](https://raw.githubusercontent.com/OpenEnergyPlatform/ontology/6d39716f2809d65a7fd5b3a1e75fbea4f76da5fe/figures/OEOModuleVis.svg)
_Ontology structure at time of release 1.0.0_

## 2. Open Ontology Files
There are at least three ways to open your chosen file in protégé:
- double click it in the file explorer of your system. If protégé doesn't open by default, right click on it and chose protégé under "open with"
- open protégé. In the menu click file -> open
- if you already have one module open you can quickly switch to another at the top of the program window
![module switch menu](https://user-images.githubusercontent.com/36884905/85980527-dfff0100-b9e2-11ea-8c8c-b6242e2b65f8.png)

## 3. Implement your Changes
This section lists common changes to make to the ontology:

### Add Classes
Please make sure you set your protégé preferences to [numeric identifiers](https://github.com/OpenEnergyPlatform/ontology/wiki/Numerical-Identifiers)!
1. Open Entities tab
2. Select parent class
3. Click the yellow icon on the left to add a new class as subclass 

![add subclass](https://user-images.githubusercontent.com/56925445/86027976-9d184a00-ba31-11ea-8a76-c9ec60d89233.png)

### Add Relation to a Class
Relations say sth about how the class is related to other classes. They are written in a formal language
1. Open Entities tab
2. Select the class
3. Click the plus next to "SubClass Of" (or the appropriate field) in the Description window 

![description window](https://user-images.githubusercontent.com/36884905/85980682-26546000-b9e3-11ea-96a3-0200de9c028a.png)


### Add Annotation to a Class
Annotations say something about the class itself. They contain additional information in natural language, like definitions and term trackers.
1. Open Entities tab
2. Select the class
3. Click the plus next to "Annotations" in the Annotations window 

![annotations window](https://user-images.githubusercontent.com/36884905/85980620-0f157280-b9e3-11ea-93e7-303deb4e7d7c.png)

Every class must have at least the following three annotations:
1. A `label` which is the name of the class.
2. The `definition` that was agree upon in an issue (or an OEO dev meeting).
3. A [`term tracker item`](/OpenEnergyPlatform/ontology/wiki/term-tracker-item) which includes both the issue of the discussion and the pull request implementing the class (or changes to the class). An example might look like:
```
issue: https://github.com/OpenEnergyPlatform/ontology/issues/123
pull request: https://github.com/OpenEnergyPlatform/ontology/pull/456
```

## Protégé Settings for Adding to Imported Ontologies
Protégé allows you to choose between the following two options:
- Add fresh axioms to active ontology
- Add fresh axioms to subject defining ontology

This setting can be found under File->Preferences->General->Axioms

Changing this from _active ontology_ to _subject defining ontology_ saves a lot of time. Choosing the option _Add fresh axioms to subject defining ontology_ you only have to open `oeo.omn`, which imports all other modules, and it is possible to add all axioms there. Protegé then sorted them into the correct module automatically.
Another use case are term tracker items: After implementing a feature and opening a PR, you don't have to go through all the modules you worked on again to add term tracker items, but you can do everything from `oeo.omn`.

**It is recommended to always using the option _Add fresh axioms to subject defining ontology_**, since it is what we want to do in the OEO for most cases. The only exception is annotating entities from the external modules (i.e, iao- , ro- and uo-module), where you don't want to change the external module itself, but this case is rather rare.

## Tips for Working with Protégé

### Expand the Whole Tree View Automatically

- <kbd>ALT</kbd> + <kbd>CLICK</kbd> **(Windows)**
- <kbd>OPTION</kbd> + <kbd>CLICK</kbd> **(Mac)**

on top-level node [as described in 🔗](https://mailman.stanford.edu/pipermail/protege-user/2015-January/002002.html)

![grafik](https://user-images.githubusercontent.com/101630316/177110388-5b9f6ba4-3cd3-4e1c-994c-6745ff3fc409.png)