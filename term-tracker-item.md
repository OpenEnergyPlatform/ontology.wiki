# term tracker item
The term tracker item is an annotation to link a class in the ontology to the corresponding issue and pull request.

![example image of a term tracker item](https://user-images.githubusercontent.com/56925445/78230560-c88ea580-74d1-11ea-921c-a9606c69563f.png)

To add the annotation in protege:
1. select the class in the class hierarchy window
2. click the plus sign next to "Annotation" in the annotations window where definitions etc are added
3. choose "term tracker item" in the list of annotations on the left side of the opened window (should be all the way down the list)
4. write the annotation. It's structured like this:

     issue: https://github.com/OpenEnergyPlatform/ontology/issues/227  
     pull request: https://github.com/OpenEnergyPlatform/ontology/pull/279

5. if there are already term tracker annitations for this term, add your term track AT THE TOP of the annotation.
     
6. save and push your changes as usual