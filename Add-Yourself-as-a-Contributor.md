## Overview

This page describes ...

- how get access rights to **the repository**
- how add yourself as contributor to **the ontology** <br> This is necessary for the [numerical identifers](https://github.com/OpenEnergyPlatform/ontology/wiki/Numerical-Identifiers) used in the ontology.

Please note: The following steps are designed not only to add yourself as a contributor but in same time represent your very first material contribution to the ontology itself. Going through the process and finishing it successfully ensures you, that you can contribute to the OEO in a proper way.   

| This workflow is ... |     |
| -------------------- | --- |
| ... predecessor of       |  **[numerical-identifer set-up](https://github.com/OpenEnergyPlatform/ontology/wiki/Numerical-Identifiers)**   |


***

**Note: Before starting the workflow below, please take a close look at the [OEA ontology course](https://openenergyplatform.github.io/academy/courses/05_ontology/) and introduce yourself in an oeo-dev meeting.**

## Workflow


1. 🐙 Become a member of the GitHub-Teams

     - Use the [OEP - Contact Form](https://openenergy-platform.org/contact/) to request access. Please name your **GitHub Handle** and the corresponding team(s) you want to be part of.
     - If you are already a member of the [Open Energy Family](https://github.com/orgs/OpenEnergyPlatform/people) Organisation, directly contact one of the members of the [@oeo-community-manager](https://github.com/orgs/OpenEnergyPlatform/teams/oeo-community-manager/). 
     
     By being added you gain the access permission needed to work on this repository. <br>
     **You have to accept the invitation first!** Otherwise the next steps will partially not work. 


2. 🔶 **Clone the ontology to your local machine** <br> 

3. **Check for next available user-id via ...**

     - 🐙: Look for open **issues** concerning adding new users <br>
**AND**
     - 🐙: Look for open **pull-requests** concerning adding new users <br>
**AND**
         - 📙: Open the `oeo.omn`-file and look in the "Active ontology tab" for the latest `dc:contributor`-annotation <br>
**OR**
         - 📝: Open the `oeo.omn`-file and search for the latest `dc:contributor`-annotation

4. 🐙 **Create an issue for your user-id** <br> Name the issue `Add new contributor/user` and append the next available user-id (latest entry + 1) as a **four-digit number**

5. 🔶 **Create branch named `feature-YourIssueNumber-add-new-contributor` from dev** <br> Use either ...
     -  **GitHub-Desktop** <br> or 
     - the **command line** via `git checkout -b feature-YourIssueNumber-add-new-contributor` <br> **Quick-Tip 🔎:** The naming is consitent with our Git-convention 🏷TODO/ADD_LINK


6. 📙 or 📝 **Add yourself as a contributor in the ontology**
     - Create a `dc:contributor`-annotation in the `oeo.omn`-file according to the following pattern: <br> `0000 FirstName LastName (@GitHub-username)` (`0000` is to be replaced by your new user-id!)
     - Add yourself in CITATION.cff using a text editor.

7. 🔶 **Stage, commit and push the new changes** (you don't need to add a term-tracker this time) <br> Use either ...
     -  **GitHub-Desktop** <br> or 
     - the **command line** via `git push --set-upstream origin feature-YourIssueNumber-add-new-contributor`

8. 🐙 **Create a pull-request and wait for acceptance**

9. 🐙 **After being accepted, merge pull request**

10. 🐙 **Delete branch**

11. **You obtained your contributor-id, adjust the numerical identifiers now** <br> Follow the [next guide](https://github.com/OpenEnergyPlatform/ontology/wiki/Numerical-Identifiers) to adjust your Protege settings to numerical identifiers.


---
This page is based on [#1094](https://github.com/OpenEnergyPlatform/ontology/issues/1094)

