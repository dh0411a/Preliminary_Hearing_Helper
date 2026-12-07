import os
import glob
import subprocess

import requests

API_URL = "https://ollama.com/api/chat"
HEADERS = {"Authorization": "Bearer " + os.environ["OLLAMA_API_KEY"]}

read_file_tool_schema = {
    "type": "function",
    "function": {
        "name": "read_file",
        "description": "Use this when the user wants read a file.",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "the path of the file to read"},
            },
            "required": ["path"]
        }
    }
}

list_files_schema = {
    "type": "function",
    "function": {
        "name": "list_files",
        "description": "Use this when the user wants to list files in the current working directory by default, or in a named directory.",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "the path of the directory on which to list the files."}
            },
            "required": []
        }
    }
}
write_file_tool_schema = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Use this when the user wants write a file.",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "the path with filename and extension of the file to write. Only .txt and .py."},
                "content": {"type": "string", "description": "the contents of the file."}
            },
            "required": ["path", "content"]
        }
    }
}



def agent(messages):
    tools = [
        read_file_tool_schema, list_files_schema, write_file_tool_schema
    ]

    payload = {
        "model": "gpt-oss:120b",
        "messages": messages,
        "stream": False,
        "tools": tools
    }
    response = requests.post(
        API_URL,
        headers=HEADERS,
        json=payload,
        timeout=300,
    )
    response.raise_for_status()
    data = response.json()
    message = data["message"]
    return message

tool_called = True
messages = [
    {"role": "user", 
     "content": "Act as a legal analyst for a criminal preliminary hearing in Pennsylvania. Look at Affidavit_Filename.txt in the Affidavits folder and then analyze whether the State will be able to satisfy a prima facie (a prima facie case means that more likely than not a crime has been committed and more likely than not the defendant commit that crime. the commonwealth does not need to prove that the crime happened beyond a resonable doubt yet.) case for the charge. To do this, go through each element of a crime (the numbered descriptions of crimes, an ; or indicates that only one of the situations needs to apply whereas an ; and means that all of the elements must apply to satisfy the crime) and determine whether the facts satisfy each required element. To determine what elements to analyze, find the crime being charged (referenced by the name or the § number) and use the corresponding statute from the PA_Statutes folder. Create a new .txt file for each affidavit you review (call it the affidavit file name with the addition of _answer) and input your answer in that file and place the file in the Answers folder: make sure your interpretation of the statutes is exact; if the affidavit does not include a detail (such as the severity of an injury) do not assume the severity (but intent or severity or facts CAN be assumed when there are surrounding facts the point to the existence of the fact. A prima facie case is a low bar and is essentially whether it likely happened or not). Your answer should be in IRAC (Issue, Rule, Analysis, and Conclusion) format where (in the analysis section) each element is paired with a fact (or surrounding facts that point to the existence of the fact in question) and the conclusion briefly touches on whether the state has a prima facie case and then states which elements are satisfied. "}
]
while tool_called:
    message = agent(messages)
    #print(message) commenting this out for clarity when running program
    tool_called = "tool_calls" in message

    if tool_called:
        #print("tool called!") commenting this out for clarity when running program
        tool_calls = message["tool_calls"]
        tool_call = tool_calls[0]

        function_name = tool_call["function"]["name"]
        function_arguments = tool_call["function"]["arguments"]

        if function_name == "list_files":
            path = "."
            if "path" in function_arguments:
                path = function_arguments["path"]
            #print(f"arguments for list_files: {path}") commenting out for clarity when running
            #files = "\n".join(os.listdir(path))
            files = glob.glob(f"{path}/*")
            output = files

        if function_name == "read_file":
            path = function_arguments["path"]
            with open(path, "r") as file:
                file_content = file.read()
            output = file_content
        
        
        if function_name == "write_file":
            path = function_arguments["path"]
            content = function_arguments["content"]

            with open(path, "w") as file:
                file.write(content)
            
            output = f"File written to {path} with content: {content}"

        #if function_name == "run_python_file":
           # path = function_arguments["path"]
           # result = subprocess.run(['python','path'], capture_output=True, check=True)
           # output = f"output of python {path}: {result}"
       
        
        tool_message = {
            "role": "tool",
            "content": f"The output of tool {function_name} is: {output}"
        }
        messages.append(tool_message)
    else:
        ai_message = {
            "role":  message["role"],
            "content": message["content"]
        }
        messages.append(ai_message)

last_message = messages[-1]
import pprint
printer = pprint.pprint
# printer(last_message)

#printer(messages)
