Task 6: Loops & Iterations - Refining Your Research
Why Loops Matter in Research
Sometimes one search isn't enough. LangGraph lets your workflow loop back to improve results:
Refine search queries based on initial results
Gather more information when needed
Validate findings before proceeding
How Loops Work in Your Research Workflow (click to expand)
START
Search
Query web
Evaluate
Check quality
END
good
needs more info
3x
max loops
How to Create Loops (click to expand)
from langgraph.graph import StateGraph, START, END

# Simple loop: Node decides whether to continue or stop
def should_continue(state):
    '''Router function: decides loop or end'''
    if state["iteration"] < 3 and state["quality"] < 0.7:
        return "search"  # Loop back
    return "end"      # Exit loop

# Add conditional edge for the loop
workflow.add_conditional_edges(
    "evaluate",
    should_continue,
    {
        "search": "search",   # Loop back to search
        "end": END           # Exit workflow
    }
)
Loop Control Strategies (click to expand)
1. Counter-Based Loops
if state["iteration"] < MAX_ITERATIONS:
    return "continue"
2. Quality-Based Loops
if state["confidence_score"] < THRESHOLD:
    return "refine_search"
3. Content-Based Loops
if "need more info" in state["analysis"]:
    return "gather_more"
📝 Try It Yourself:
$ python /root/code/task6/loops_demo.py
Watch how the workflow loops to refine search results!

 python loops_demo.py

🔄 LOOPS & ITERATIONS DEMO
========================================

🏗️ Building workflow with loop...

========================================
🚀 RUNNING LOOP TESTS
========================================

📝 Testing query: 'What is LangGraph?'
----------------------------------------

🔍 Search Node (Iteration 1)
   → Found basic information

📊 Evaluate Node
   → Quality: Needs improvement (score: 0.3)

🚦 Router Decision:
   → Quality insufficient (0.3) - continuing loop

🔍 Search Node (Iteration 2)
   → Found detailed information

📊 Evaluate Node
   → Quality: Good (score: 0.6)

🚦 Router Decision:
   → Quality insufficient (0.6) - continuing loop

🔍 Search Node (Iteration 3)
   → Found comprehensive information

📊 Evaluate Node
   → Quality: Excellent (score: 0.9)

🚦 Router Decision:
   → Max iterations (3) reached - exiting loop

✨ Summarize Node
   → Generated final answer

📈 Results:
   Total iterations: 3
   Final quality: 0.9
   Answer: LangGraph is a framework designed to facilitate natural language understanding and generation by rep...

📝 Testing query: 'How do loops work in workflows?'
----------------------------------------

🔍 Search Node (Iteration 1)
   → Found basic information

📊 Evaluate Node
   → Quality: Needs improvement (score: 0.3)

🚦 Router Decision:
   → Quality insufficient (0.3) - continuing loop

🔍 Search Node (Iteration 2)
   → Found detailed information

📊 Evaluate Node
   → Quality: Good (score: 0.6)

🚦 Router Decision:
   → Quality insufficient (0.6) - continuing loop

🔍 Search Node (Iteration 3)
   → Found comprehensive information

📊 Evaluate Node
   → Quality: Excellent (score: 0.9)

🚦 Router Decision:
   → Max iterations (3) reached - exiting loop

✨ Summarize Node
   → Generated final answer

📈 Results:
   Total iterations: 3
   Final quality: 0.9
   Answer: Loops in workflows allow repeated execution of a set of actions until a specified condition is met. ...

========================================
💡 KEY INSIGHTS
========================================

1. Loops enable iterative refinement
2. Router functions control loop flow
3. Always set max iterations to prevent infinite loops
4. Quality thresholds provide early exit
5. State accumulates through iterations


✅ Completion marker saved to /root/loops-complete.txt

root@controlplane ~/code/task6 via 🐍 v3.12.3 (venv) ➜  