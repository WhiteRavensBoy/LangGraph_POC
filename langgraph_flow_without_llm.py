# Three pillers of langgraph -> state nodes edges

from typing import TypedDict
from langgraph.graph import StateGraph, START, END


#state is plain typeddict. every node will read and write from it
class Patient_State(TypedDict):
    patient_name: str
    physician_notes: str
    cardiologist_notes: str
    surgeon_notes: str


# A node is just a python function
def general_physician_node(state: Patient_State) -> dict:
    print("general physician examining patient",state["patient_name"])
    
    notes = "patient report is chest pain and shortness of breath. Heart rate elevated."

    return {"physician_notes": notes}


def cardiologist_node(state: Patient_State) -> dict:
    print("cardiologist reads general physician notes: ",state["physician_notes"])
    
    notes = "Angiography completed. significant arterial blockage detected. Surgery strongly recommended"

    return {"cardiologist_notes": notes}


def surgeon_node(state: Patient_State) -> dict:
    print("Surgeon reading general physicial notes: ",state["physician_notes"])
    print("Surgeon reading cardiologist notes:  ",state["cardiologist_notes"])
    
    notes = "Bypass surgery (CABG) scheduled"

    return {"surgeon_notes": notes}


#Build the Graph
builder = StateGraph(Patient_State)

# add nodes - 1st arg is node name, 2nd arg is function
builder.add_node("general_physician", general_physician_node)
builder.add_node("cardiologist",      cardiologist_node)
builder.add_node("surgeon",           surgeon_node)

#Add edges - defines execution order
builder.add_edge(START, "general_physician")
builder.add_edge("general_physician", "cardiologist")
builder.add_edge("cardiologist", "surgeon")
builder.add_edge("surgeon", END)

#compile the graph into runnable
graph = builder.compile()

initial_state: Patient_State = {
    "patient_name": "Rakesh",
    "physician_notes": "",
    "cardiologist_notes": "",
    "surgeon_notes": "",
}

final_state = graph.invoke(initial_state)

print(final_state)