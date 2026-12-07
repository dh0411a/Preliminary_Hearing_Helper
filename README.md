# Final-Project(Damian Hunt)
An AI agent that assists in initial determinations of whether a prima facie burden is met. Upload police affidavits and the agent will predict whether a prima facie burden has been met for the state of Pennsylvania with commonly charged crimes.


This agent helps with the analysis of police affidavits to determine whether there is a prima facie case. A prima facie case in Pennsylvania only requires that the Commonwealth establish that more likely than not a crime was committed and that more likely than not the defendant committed that crime. The burden of proof is low at this stage and serves more as a confirmation that criminal conduct likely occurred and that the defendant was likely the person responsible. 

The initial stages of the program were able to identify when the prima facie elements were satisfied, but the agent would often make assumptions of facts that were not in the affidavit. To make the agent’s analysis more accurate, I ran the program with a series of test affidavits and each time it performed an incorrect analysis, I added more clarification instructions to fix the analysis. One particular issue was the agent assuming the severity of conduct (when there were no facts that confirmed the severity) or failing to assume intent (when there were contextual facts present that pointed to a defendant’s intent). To improve on this, I gave instructions to the agent to help differentiate between the lack of a fact and when a fact was not stated but can be inferred from surrounding facts. By giving the agent specific instructions on how to perform its analysis, the analysis improved and became more accurate. One particular trouble was making sure the agent was able to perform an analysis of the correct elements. Sometimes the agent would analyze non-required elements as required and incorrectly state that the Commonwealth would not be able to satisfy a prima facie burden based on an issue that would change the grading of the crime, but not necessarily have an impact on whether a prima facie burden was met. To fix this, I had to perform some more prompt-engineering. By instructing the agent how to determine what elements were necessary and what were not, this issue was fixed with the basic crimes that I tested.

The final hurdle for this program was making it more user-friendly. I wanted to ensure that the analysis document that was created was formatted in a consistent manner so that in a real-world use scenario an attorney would be able to upload the day’s caseload and be able to quickly parse through and determine which cases might require more attention. To do this, I instructed the agent to format the analysis document based on an IRAC format and gave specific instructions on how to format the conclusion. While the analysis for each crime will be different, the conclusion for a prima facie burden will be the same: either it is likely met or it is not met. By prompting the agent to conclude on this overall prima facie determination and then identify which elements were satisfied or unmet, the agent created a more consistently formatted analysis document which makes it easier for an attorney to make sense of what kind of cases they have for the day.

(An affidavit has been provided for test-runs by the Professor in the affidavits folder called "Test_Affidavit.txt")

Instructions:

1. Upload any affidavits (MUST be in .txt format) for analysis to the affidavits folder.
   - Right click on the affidavits folder.
   - Select “Upload” from the options that appear.
   - Select a .txt file to upload.
2. Make sure the criminal statute to be evaluated is in the PA_Statutes folder. If the statute that is the substance of the affidavit is not present, then that could     create issues. 
    - (Additional statutes can be added, but a selection of commonly occurring crimes are already in the program).
    -  Other statutes can be added by right clicking on the PA_Statutes folder and uploading a .txt file containing the statute.
3. When all the prerequisite files are uploaded, open the agent.py file by clicking on it (in the Explorer sidebar on the left of the page).
4. Input the file name of the affidavit you want analyzed into the program.
    - Scroll down in the program to line 82 where it says “content”: “Act as a legal analyst..
    - Here you can direct the agent’s attention to a specific affidavit for analysis by asking it to look at the affidavit you uploaded. Write in the name of your file name (where the following example says Affidavit_Filenamehere.txt) to replace any old files that are there.
        - Act as a legal analyst for a criminal preliminary hearing in Pennsylvania. Look at Affidavit_Filenamehere.txt in the Affidavits folder and … 
        - Simply replace the file name 
    - Be careful to only make changes to the Filename section and to be precise when writing the file name of the affidavit for analysis.
        - You can simply highlight the name of the previous affidavit that was analyzed, delete the old file name, and write in the file name of the new affidavit.
5.Run the program.
    - Open the Terminal.
    - Type in the Terminal: python agent.py
    - Press Enter.
    - The program will create a .txt document with analysis in the “Answers” folder. The name of the Answer document will be the name of the Affidavit file with an “_answer” ending.
    



