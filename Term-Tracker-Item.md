The term tracker item is an annotation to link a class in the ontology to the corresponding issue and pull request.

![example image of a term tracker item](https://user-images.githubusercontent.com/56925445/78230560-c88ea580-74d1-11ea-921c-a9606c69563f.png)

To add the annotation in protege:
1. Select the class in the class hierarchy window.
2. Click the plus sign next to "Annotation" in the annotations window where definitions etc are added.
3. Choose "term tracker item" in the list of annotations on the left side of the opened window (should be all the way down the list)
4. Write the annotation. It's structured like this:
```
     issue: https://github.com/OpenEnergyPlatform/ontology/issues/227  
     pull request: https://github.com/OpenEnergyPlatform/ontology/pull/279
```

5. If there are already term tracker annotations for this term, add your term track _AT THE BOTTOM_ of the annotation.
6. Add a brief description above your new links.
7. Save, commit and push your changes as usual.