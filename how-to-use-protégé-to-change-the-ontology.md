When an issue is discussed and a conclusion reached, it's time for the implementation. Follow the CONTRIBUTING.md to get git set up to implement the changes.

## 1. Choose the right ontology module file
The OEO is structured in several modules with different scopes. If you just change existing classes, find out in which module they are created (please don't confuse with files were they were just imported) and change them there. In most cases please don't make the changes in the oeo.omn file. Most classes there were created in another module and just imported here. 

If you add new classes add them in the file that's most appropriate for your topic:
- oeo.omn: Change this file if your concepts combine two or more modules and therefore can't be classified in any of the other modules. This should only be the case with object properties that link concepts from different modules together.
- oeo-physical.omn: Change this file if your concepts concern the "physical world of energy systems modeling" like artificial objects or portion of matter.
- oeo-model.omn: Change this file if your concepts concern models, studies or other aspects of modeling and documents.
- oeo-social.omn: Change this file if your concepts concern social aspects like sectors, persons or organisations.
Please don't hesitate to ask in your issue where to implement your changes.

## 2. Open ontology files
There are at least three ways to open your chosen file in protégé:
- double click it in the file explorer of your system. If protégé doesn't open by default, right click on it and chose protégé under "open with"
- open protégé. In the menu click file -> open
- if you already have one module open you can quickly switch to another at the top of the program window
![module switch menu](https://user-images.githubusercontent.com/36884905/85980527-dfff0100-b9e2-11ea-8c8c-b6242e2b65f8.png)

## 3. Implement your changes
This section lists common changes to make to the ontology:

### Add classes