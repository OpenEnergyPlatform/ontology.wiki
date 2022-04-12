----- ⚠ ATTENTION ⚠ -----

This page is **work in progress** (🚧 WIP)!

Discussions concerning this can be found in issue [#1104](https://github.com/OpenEnergyPlatform/ontology/issues/1104)

----- ⚠ ATTENTION ⚠ -----

---

## Overview

This page describes ...

- how to **create a PR** (developer-guide)
- how to **review a PR** (reviewer-guide)

| This workflow is ... |     |
| -------------------- | --- |
| ... successor of       |  **implementation-workflow**  🏷TODO/_ADD_LINK_ |
| ... predecessor of       |  **merging-workflow** 🏷TODO/_ADD_LINK_   |


## Workflow

### Roles
A pull request requires action from multiple people:
* Developer: One person implements changes from an issue
* Reviewer: One or more persons reviewing the changes

>🏷TODO/_ADD_CONTENT_: Which type of reviewer for which PR?

### Developer-Guide: Create a pull request for your changes

For quick reference, see [condensed checklist ⚗](https://github.com/OpenEnergyPlatform/ontology/wiki/Supplementary-Checklists/_edit#pr-from-developer-perspective)

⚠: In case you're not familiar with the pull request (PR) functionality on GitHub, read through the [PR-Guide](https://help.github.com/en/articles/creating-a-pull-request) <br>
It's also a perfect refresher for your existing knowledge ;) 

**The OEO-PR-workflow differs from the standard PR-workflow!** <br>
In the middle of the process an additional commit has to be done in order to add the `term-tracker`. <br>

1. 🐙 Create a **draft pull request**
  
    - select **your branch** as `compare`
    
    - select `dev` as `base`
    
2. 🐙 Provide a **meaningful title** (short and imperative)
  
3. 🐙 **Summarize changes shortly** <br>
   A summary of the discussions and conclusions from associated issues, makes reviewing easier.

4. 🐙 **Reference related issues** <br>
   Use `closes #IssueNumber` in the title or description to link and **automatically close related issues on merging**. This keeps the issue-section tidy. <br>
  **Quick-Tip 🔎:** You might also use other [special keywords](https://help.github.com/en/github/managing-your-work-on-github/closing-issues-using-keywords) which suit your style of writing.

5. 🐙 Add appropriate labels (See [wiki](https://github.com/OpenEnergyPlatform/ontology/wiki/Usage-of-github-labels) for more information.)
   🏷TODO/_ADD_CONTENT_ : Which labels are added automatically?

🏷TODO/_ADD_CONTENT_ : You obtained your issue number

🏷TODO/_ADD_CONTENT_ : Save as a draft

🏷TODO/_ADD_CONTENT_ : Introduction to adding the term-tracker
  
6. 📝 **Update** `CHANGELOG.md` <br>
   Make sure to always reference your PR-number and pay attention to the conventions describe in the `CHANGELOG.md`.

7. 📙 **Include `term-tracker items`** <br>
    For details concerning the term-tracker, see [term tracker items](https://github.com/OpenEnergyPlatform/ontology/wiki/term-tracker-item)

    - for new classes: add the `term tracker item`
    
    - for updated classes: append your new information as described in [term tracker items](https://github.com/OpenEnergyPlatform/ontology/wiki/term-tracker-item)

8. 🔶 **Stage, commit and push the new changes** originating from including the `term tracker` information.

---

🏷TODO/_REFINE_CONTENT_

7. 🐙 [Ask](https://help.github.com/en/github/managing-your-work-on-github/assigning-issues-and-pull-requests-to-other-github-users) for review of your PR.  
  As the issue will have been discussed and agreed on prior to 
  implementation, the purpose of the review step post-implementation is to
  check that the implementation has been faithful to what was agreed. One
  or two reviewers may be needed depending on the nature of the change 
  that has been made. If the change involves adding content (A), a domain 
  expert should review the issue. If the change involves restructuring the
  ontology (B), an ontology expert should review. If the change involves 
  both changes to content and restructuring (B and C), it is best to ask 
  both an ontology expert and a domain expert to review. See the section 
  "Teams tag" of the [README](https://github.com/OpenEnergyPlatform/ontology/blob/dev/README.md) for more information about the expertise of the different team members.

2. Once the you are happy with all your changes in your branch, press the "Ready for review" button and assign one or more reviewers.

### Reviewing a pull request
The reviewer(s) should check the following items:
* Right classification and axioms
* Spelling and grammar of definitions
* CHANGELOG.md
* Term tracker items