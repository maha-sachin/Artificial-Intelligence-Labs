Task 5: Edges & Routing - Controlling Your Workflow 🛤️
What are Edges and Routing? Edges connect your nodes and define how data flows through your graph. Routing adds intelligence, letting your graph make decisions about which path to take. Together, they control your entire workflow - like a GPS system that not only knows the roads but also chooses the best route!
🗺️ Types of Edges in LangGraph (click to expand)
Normal Edge
A
B
Always goes from A to B
Conditional Edge
A
B
C
Chooses path based on logic
Entry/Exit Points
START
Node
END
Define graph boundaries
🚦 How Conditional Routing Works (click to expand)
Input
Router
Path A
condition_1
Path B
condition_2
Path C
default
END
🔧 Edge Methods & Router Functions (click to expand)
add_edge() - Normal Flow
workflow.add_edge("node_a", "node_b")
workflow.add_edge(START, "first")
workflow.add_edge("last", END)
add_conditional_edges()
def router(state):
    if state["score"] > 0.5:
        return "success"
    return "retry"

workflow.add_conditional_edges(
    "check", router,
    {"success": "done", 
     "retry": "fix"}
)
Router Patterns
# Binary decision
def binary_router(state):
    return "yes" if valid else "no"

# Multi-path
def category_router(state):
    return state["category"]

# Priority-based
def priority_router(state):
    if urgent: return "fast"
    return "normal"
📝 Try It Yourself:
$ python /root/code/task5/edges_routing_demo.py
Run the email routing example to see edges and conditional routing in action!


 python edges_routing_demo.py
Building email processing workflow...

==================================================
🚀 Testing Email Routing System
==================================================

==================================================
📧 Analyzing: 'Meeting tomorrow at 3pm...'
   Spam score: 0.00
✅ Processing as normal email
Result: inbox (priority: normal)

==================================================
📧 Analyzing: 'You are a WINNER! Click here for FREE prize!...'
   Spam score: 1.00
🚫 Moving to spam folder
Result: spam (priority: blocked)

==================================================
📧 Analyzing: 'URGENT: Server down, need immediate help...'
   Spam score: 0.00
⭐ Marking as important
Result: inbox (priority: high)

==================================================
📧 Analyzing: 'Check out these cat photos...'
   Spam score: 0.00
✅ Processing as normal email
Result: inbox (priority: normal)

✨ Edge & Routing Concepts Demonstrated:
  • Normal edges for fixed flow (START->analyze, nodes->END)
  • Conditional routing based on state (spam score, keywords)
  • Router function returns path decision
  • Multiple paths converge at END

root@controlplane ~/code/task5 via 🐍 v3.12.3 (venv) ➜  