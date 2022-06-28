## Overview

This page describes ...

- how to **create a PR** (developer-guide)
- how to **review a PR** (reviewer-guide)

| This workflow is ... |     |
| -------------------- | --- |
| ... successor of       |  **implementation-workflow**  🏷TODO/_ADD_LINK_ |
| ... predecessor of       |  **merging-workflow** 🏷TODO/_ADD_LINK_   |



## Important Remarks

⚠: In case you're not familiar with the pull request (PR) functionality on GitHub, read through the general [PR-Guide](https://help.github.com/en/articles/creating-a-pull-request). It's also a perfect refresher for your existing knowledge.

**The OEO-PR-workflow differs from the standard PR-workflow you might know from other projects!**

Be aware that these are the general rules, but exception might apply. 
In doubt, ask for help from the @oeo-release-team what to do. They're most familar with the process.

## Workflow

### Roles

A pull request requires action from multiple people:

- Developer: One person implementing changes from an issue
- Reviewer: One or more persons reviewing the changes

### Developer-Guide pt. I: Create a pull request for your changes

For quick reference, see [condensed checklist](https://github.com/OpenEnergyPlatform/ontology/wiki/Supplementary-Checklists/#pr-from-developer-perspective)

#### Create draft pull-request

**Start condition:** You've completed your content edits of the ontology.

1. 🐙 **Push your local git-branch** to the OEO-repository.
  
2. 🐙 Create a **draft pull request**
  
  - select **your branch** as `compare`
    
  - select `dev` as `base`
    
3. 🐙 Fill **pull-request template**
  
  - **Provide a meaningful title** (short and imperative)
    
  - **Summarize changes in a self explanatory way**  
    A summary of the discussions and conclusions from associated issues, makes reviewing easier. Ideally, the description provides all necessary information, so that reviewers do not need to read the hole discussion(s) of the associated issue(s).
    
4. 🐙 **Reference related issues**  
  Use `closes #IssueNumber` in the title or description to link and **automatically close related issues on merging**. This keeps the issue-section tidy.  
  **Quick-Tip:** You might also use other [special keywords](https://help.github.com/en/github/managing-your-work-on-github/closing-issues-using-keywords) which suit your style of writing.
  
5. 🐙 **Assign yourself** as assignee for the PR
  

#### Document your content changes

**Start condition:** You've created a draft pull request, so that you can obtain a PR-number.

In the following you'll need the PR-number which is shown next to your PR's title:

![image](https://user-images.githubusercontent.com/101630316/175609066-4a5cdbea-9fe4-472e-89ab-eec07ef19040.png)

1. 📝 **Update** `CHANGELOG.md` <br>
   Make sure to always reference your **PR-number** and pay attention to the conventions describe in the `CHANGELOG.md`.

2. 📙 **Include `term-tracker items` in ontology** <br>
    For details concerning the term-tracker, see [term tracker items](https://github.com/OpenEnergyPlatform/ontology/wiki/term-tracker-item)

    - **for new classes**: add the `term tracker item`-annotation to class definition
    
    - **for updated classes**: append your new information as described in [term tracker items](https://github.com/OpenEnergyPlatform/ontology/wiki/term-tracker-item)

    - **for individual axioms**: Normally attaching annotation directly to axioms is possible, BUT there's a bug currently.<br>Please update the `term tracker item` to the class definition in the mean time. 

3. 🔶 **Stage, commit and push the new changes** originating from including the `term tracker` information.

#### Publish your PR

**Start condition:** All changes originating from documentation are pushed to 🐙

1. 🐙 Make sure that **all CI-unit-tests passed** <br> The CI-tests ensure that there are no fundamental errors within the changes.<br>In case they fail and the error message is cryptic, don't hesitate to ask for help! <br><br>
⚠: Only proceed, if the CI-test have been successful and there are no inconsistencies! <br> In case of inconsistencies, try to find the core problem e.g. ****via Protégé's "Explain"-functionality****. <br>**Make sure that a potential fix, neither is hiding symptoms only nor is breaking the functionality which shall be implemented.**<br>New features sometimes trigger unrelated, hidden bugs which have been sleeping in the code-base for a long time!

2. 🐙 **[Ask](https://help.github.com/en/github/managing-your-work-on-github/assigning-issues-and-pull-requests-to-other-github-users) for review** of your PR by assigning reviewers<br>
Assign **1-2 participants of the issue-discussion** as reviewers.<br><br>
Reviews ensure that implementations reflect the aspects agreed on during discusssion. <br>
If the review requires **special expertise, contact a dedicated team-members**.<br>See the [team-tag section in `README.md`](https://github.com/OpenEnergyPlatform/ontology/blob/dev/README.md#teams) which contains more information about the expertise of different team members.

3. 🐙 **Press "Ready for review"-button** <br>
This will publish your PR 🎉<br>Make sure to read the rest of this workflow.<br>**After the review you take responsability for merging your proposed changes.**

### Reviewer-Guide: Check changes introduced by a pull-request

For quick reference, see [condensed checklist 🏷TODO/_ADD_LINK_]()

The OEO-development spans multiple areas of expertise (domain knowledge, git functionalities, ontology specifications, etc.).

**Not every reviewer can comment on every aspect of a PR, but every contribution to a review is welcome.** <br>
So, don't be afraid to add a partial review mentioning that it only spans your field of expertise.

1. 📙 or 📝 **Review the content of changes**<br>
Depending on the nature of changes, there are different things to consider.<br>
Here are some questions to ask yourself when reviewing concerning ...<br>
      - Are classes and axioms placed correctly in the hierarchy?
      - Are spelling and grammar of definitions as well as axioms correct?
      - Are class definitions also reflected in the class axioms?
      - Are their hidden interactions in the ontology?
      - Are classes sorted correctly according to the BFO?
      - Are changes placed in the correct `oeo-module`?
      - Are all steps of specific changes done?<br>(e.g. update of class definition when moving below another parent class<br>🢂 see [implementation specific checklists](https://github.com/OpenEnergyPlatform/ontology/wiki/supplementary-checklists#-for-changing-the-ontology) for guidance
      - Are all changes intentional ones? (e.g.Sometimes Protégé rearranges things which goes wrong in rare cases)
      - Are there only changes that were previously agreed on in the discussion?

2. 📙 or 📝 **Check for `term tracker item`** <br>
There shall be an annotation for each changed class in the class description<br>⚠: Make sure that the additions don't overwrite older information.

3. 🐙 **Check `CHANGELOG.md`**<br>
Make sure that changes are noted down 
    - in the **right section** ("added"|"changed"|"deleted")
    - include the **PR-number** <br>
    **AND**
    - have an **spelling identical to their `rdfs:label`** in the ontology

4. 🐙 **Approve, comment or request changes** <br>
Depending on the previous steps provide your feedback, propose changes and work together with the pull-request author on fixing potential problems.

    - Small typos might be corrected directly by the reviewer. 
    - Directly annotating sections/lines keeps the discussion structured.
    - **Fundamental problems shall not be discussed in the PR.**<br>If things have to be re-thought, push the discussion back to the related 🐙-issue

Remember that every contribution requires effort, so show appreciation for the work done.

### Developer-Guide pt. II: Merge your changes

Remember that also review require effort, so show recognition for the review performed.

1. 🐙 Merge pull request

2. 🐙 Delete branch

3. 🐙 Close issues that have not been part of automation (e.g. Meta-Issues)

<br><br>


---

TODO: Discuss which type of review-feedback shall be used mainly.
![grafik](https://user-images.githubusercontent.com/101630316/176137692-067eeb7f-5504-4b1e-b51f-3a783ab55995.png)

On larger pull-requests a table might come in handy for providing feedback, but using something like this is not mandatory: <br>
(**Legend:** ✔=sucessfull/existent | ❓=status unclear | ❗=error | ❌=failure/non-existent)

| planned implementation | implementation successful? | term-tracker? | spell-check? | change-log? | comment                        |
| ---------------------- |:--------------------------:|:-------------:|:------------:|:-----------:| ------------------------------ |
| add `axiom` to `class` | ❗                          | ✔             | ✔            | ❌           | wrong use of `Object Property` |


---

This page is based on issue [#1104](https://github.com/OpenEnergyPlatform/ontology/issues/1104)
