Most classes in an ontology are standard named classes, but sometimes other kinds of classes can be useful too. This page contains short descriptions.

## Named Classes
The standard classes, created and defined by there name. Subclasses are manually assigned. E.g. the class bfo:object with the manually assigned subclass Person. 

## Defined Classes
Classes that have a name but are defined by a set of conditions. When a class meets all those conditions it's automatically a subclass of this class. E.g. we could create a class "NonPerson" that is defined as "every class that is not a person". Then every class that is not a person would automatically be a subclass of this class. Nobody has to classify them, the reasoner will do it by himself.

## Anonymous Classes
Classes that dont have a name and are defined by a set of conditions. When a class meets all those conditions it's automatically a subclass of this class. E.g. the class ElectricityGridComponent is a subclass of the anonymous class defined by the relation "part_of some ElectricityGrid".