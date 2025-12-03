from langgraph.graph import END, StateGraph
from langchain_core.messages import AIMessage, BaseMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from typing import List, Sequence, TypedDict

from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()

import asyncio

# -------------------------
# LLM
# -------------------------
llm = ChatGroq(model="llama-3.3-70b-versatile")

# -------------------------
# Prompts
# -------------------------
generation_prompt = ChatPromptTemplate.from_messages(
    [
        ("system",
         "You are an essay assistant writing excellent 5-paragraph essays. "
         "Generate the best essay possible for the user's request. "
         "If the user provides critique, revise your previous attempts."
        ),
        MessagesPlaceholder(variable_name="messages"),
    ]
)

reflection_prompt = ChatPromptTemplate.from_messages(
    [
        ("system",
        "You are a teacher grading an essay submission. "
        "Provide detailed critique and recommendations for improvements."
        ),
        MessagesPlaceholder(variable_name="messages"),
    ]
)

generate = generation_prompt | llm
reflect = reflection_prompt | llm

# -------------------------
# Graph State
# -------------------------
class NodeState(TypedDict):
    messages: List[BaseMessage]

# -------------------------
# Nodes
# -------------------------
async def generation_node(state: NodeState):
    msgs = state["messages"]
    result = await generate.ainvoke({"messages": msgs})
    return {"messages": msgs + [result]}

async def reflection_node(state: NodeState):
    msgs = state["messages"]

    # Reverse roles for reflection
    cls_map = {
        "aimessage": HumanMessage,
        "humanmessage": AIMessage,
    }

    translated = [msgs[0]] + [
        cls_map[m.__class__.__name__.lower()](content=m.content)
        for m in msgs[1:]
    ]

    result = await reflect.ainvoke({"messages": translated})

    # Treat reflection output as human feedback
    feedback = HumanMessage(content=result.content)

    return {"messages": msgs + [feedback]}

# -------------------------
# Conditional routing
# -------------------------
def should_continue(state: NodeState):
    if len(state["messages"]) > 6:
        return END
    return "reflect"

# -------------------------
# Build Graph
# -------------------------
builder = StateGraph(NodeState)

builder.add_node("generate", generation_node)
builder.add_node("reflect", reflection_node)

builder.set_entry_point("generate")
builder.add_conditional_edges("generate", should_continue)
builder.add_edge("reflect", "generate")

graph = builder.compile()

# -------------------------
# Run
# -------------------------
async def run():
    last = None
    async for event in graph.astream(
        {"messages": [
            HumanMessage(content="Generate an essay on the topicality of The Little Prince and its message in modern life")
        ]},
    ):
        last = event 
    print(last)

asyncio.run(run())
