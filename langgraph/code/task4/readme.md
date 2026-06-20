Task 4: Nodes - Your Workflow Workers
What are Nodes? Nodes are the workers in your LangGraph workflow. Each node is a function that processes the state, performs specific tasks, and returns updates. Think of them as specialized team members, each with a unique role!
How Nodes Work in Your Workflow 🏗️ (click to expand)
START
Input
Node
Receives data
Validates input
Process
Node
Transforms data
Business logic
Output
Node
Returns results
Updates state
END
💡 Each node is a function that processes state and returns updates
Types of Nodes You Can Build 📚 (click to expand)
1️⃣ Simple Function Node
def simple_node(state):
    # Read state
    data = state["data"]
    # Process
    result = data.upper()
    # Return updates
    return {"result": result}
2️⃣ LLM-Powered Node
def llm_node(state):
    prompt = state["prompt"]
    response = llm.invoke(prompt)
    return {
        "ai_response": response
    }
3️⃣ Tool-Using Node
def tool_node(state):
    query = state["query"]
    results = search_tool(query)
    return {
        "search_results": results
    }
4️⃣ Conditional Node
def router_node(state):
    if state["score"] > 0.8:
        return {"route": "success"}
    else:
        return {"route": "retry"}
📝 Try It Yourself:
$ python /root/code/task4/nodes_demo.py
Run the example to see how different types of nodes work together!


python nodes_demo.py

🔨 NODES DEMO - Your Workflow Workers
========================================

Building workflow with 4 nodes...
Connecting nodes: input → analyze → sentiment → output

========================================
🚀 RUNNING WORKFLOW TESTS
========================================

--- Test 1 ---

📥 Input Node: Receiving text...
   → Received: 'This is a great example of how nodes work together!'

🔍 Analyze Node: Processing text...
   → Word count: 10

😊 Sentiment Node: Checking mood...
   → Sentiment: positive 😊

📤 Output Node: Generating result...

========================================
📊 ANALYSIS COMPLETE
========================================
📝 Text: 'This is a great example of how nodes work together...'
📏 Word Count: 10 words
💭 Sentiment: positive 😊
========================================

--- Test 2 ---

📥 Input Node: Receiving text...
   → Received: 'I feel bad about this terrible situation.'

🔍 Analyze Node: Processing text...
   → Word count: 7

😊 Sentiment Node: Checking mood...
   → Sentiment: negative 😔

📤 Output Node: Generating result...

========================================
📊 ANALYSIS COMPLETE
========================================
📝 Text: 'I feel bad about this terrible situation.'
📏 Word Count: 7 words
💭 Sentiment: negative 😔
========================================

--- Test 3 ---

📥 Input Node: Receiving text...
   → Received: 'Just a normal text.'

🔍 Analyze Node: Processing text...
   → Word count: 4

😊 Sentiment Node: Checking mood...
   → Sentiment: neutral 😐

📤 Output Node: Generating result...

========================================
📊 ANALYSIS COMPLETE
========================================
📝 Text: 'Just a normal text.'
📏 Word Count: 4 words
💭 Sentiment: neutral 😐
========================================

========================================
💡 KEY INSIGHTS ABOUT NODES
========================================

1. **Input Node**: Validates and prepares data
2. **Analyze Node**: Processes and transforms data
3. **Sentiment Node**: Makes decisions based on state
4. **Output Node**: Formats and presents results

Each node:
- Receives the current state
- Performs its specific task
- Returns updates to the state
- Passes control to the next node

Nodes are the building blocks of your workflow!


✅ Completion marker saved to /root/nodes-complete.txt

root@controlplane ~/code/task4 via 🐍 v3.12.3 (venv) ➜  