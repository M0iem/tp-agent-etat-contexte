# agent_tp.py
# TP complet sur les agents LangChain avec contexte et état

from dataclasses import dataclass
from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langchain.messages import HumanMessage, ToolMessage
from langchain.tools import tool, ToolRuntime
from langchain.agents import AgentState
from langgraph.types import Command
from langgraph.checkpoint.memory import InMemorySaver

# ============================================
# PARTIE 1 : Définir une classe de contexte
# ============================================

@dataclass
class ColourContext:
    favourite_colour: str = "blue"
    least_favourite_colour: str = "yellow"

# Initialiser le modèle
model = ChatOllama(model="llama3.2:3b")

# ============================================
# PARTIE 2 : Agent sans contexte
# ============================================
print("\n" + "="*50)
print("PARTIE 2: Agent sans contexte")
print("="*50)

agent = create_agent(
    model=model,
    context_schema=ColourContext
)

response = agent.invoke(
    {"messages": [HumanMessage(content="What is my favourite colour?")]},
    context=ColourContext()
)
print("Réponse:", response['messages'][-1].content)

# ============================================
# PARTIE 3 : Agent avec contexte
# ============================================
print("\n" + "="*50)
print("PARTIE 3: Agent avec contexte")
print("="*50)

@tool
def get_favourite_colour(runtime: ToolRuntime) -> str:
    """Get the favourite colour of the user"""
    return runtime.context.favourite_colour

@tool
def get_least_favourite_colour(runtime: ToolRuntime) -> str:
    """Get the least favourite colour of the user"""
    return runtime.context.least_favourite_colour

agent = create_agent(
    model=model,
    tools=[get_favourite_colour, get_least_favourite_colour],
    context_schema=ColourContext
)

response = agent.invoke(
    {"messages": [HumanMessage(content="What is my favourite colour?")]},
    context=ColourContext()
)
print("Réponse:", response['messages'][-1].content)

# ============================================
# PARTIE 4 : Changement de contexte
# ============================================
print("\n" + "="*50)
print("PARTIE 4: Changement de contexte")
print("="*50)

response = agent.invoke(
    {"messages": [HumanMessage(content="What is my favourite colour?")]},
    context=ColourContext(favourite_colour="green")
)
print("Réponse avec couleur modifiée:", response['messages'][-1].content)

# ============================================
# PARTIE 5 : Définir un état personnalisé
# ============================================
print("\n" + "="*50)
print("PARTIE 5: Définir un état personnalisé")
print("="*50)

class CustomState(AgentState):
    favourite_colour: str

# ============================================
# PARTIE 6 : Agent qui modifie un état
# ============================================
print("\n" + "="*50)
print("PARTIE 6: Agent qui modifie un état")
print("="*50)

@tool
def update_favourite_colour(favourite_colour: str, runtime: ToolRuntime) -> Command:
    """Update the favourite colour of the user in the state once they've revealed it."""
    return Command(update={
        "favourite_colour": favourite_colour,
        "messages": [ToolMessage("Successfully updated favourite colour", tool_call_id=runtime.tool_call_id)]
    })

agent = create_agent(
    model=model,
    tools=[update_favourite_colour],
    checkpoint=InMemorySaver(),
    state_schema=CustomState
)

response = agent.invoke(
    {"messages": [HumanMessage(content="My favourite colour is green")]},
    {"configurable": {"thread_id": "1"}}
)
print("Réponse:", response['messages'][-1].content)

# ============================================
# PARTIE 7 : Agent qui récupère un état
# ============================================
print("\n" + "="*50)
print("PARTIE 7: Agent qui récupère un état")
print("="*50)

@tool
def read_favourite_colour(runtime: ToolRuntime) -> str:
    """Read the favourite colour of the user from the state."""
    try:
        return runtime.state["favourite_colour"]
    except KeyError:
        return "No favourite colour found in state"

agent = create_agent(
    model=model,
    tools=[update_favourite_colour, read_favourite_colour],
    checkpoint=InMemorySaver(),
    state_schema=CustomState
)

# Première interaction - enregistrer la couleur
response = agent.invoke(
    {"messages": [HumanMessage(content="My favourite colour is green")]},
    {"configurable": {"thread_id": "1"}}
)
print("Réponse (enregistrement):", response['messages'][-1].content)

# Deuxième interaction - récupérer la couleur
response = agent.invoke(
    {"messages": [HumanMessage(content="What's my favourite colour?")]},
    {"configurable": {"thread_id": "1"}}
)
print("Réponse (récupération):", response['messages'][-1].content)

print("\n" + "="*50)
print("TP terminé!")
print("="*50)