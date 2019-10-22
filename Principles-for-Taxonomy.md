### Principle of single inheritance.
Strive to build the ontology monohierarchically, i.e. each term has at most one parent. 

Bad example: 

                             role
                            /    \
                   socialRole    biologicalRole
                            \    /
                          motherRole

Good example:

                             role
                              |
                          motherRole
                            /    \
         biologicalMotherRole    adoptedMotherRole
