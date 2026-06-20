Task 3: StateGraph - The Heart of LangGraph
What is StateGraph?
StateGraph manages your application's data throughout the workflow. Unlike sequential chains, state persists and accumulates across all nodes - like a shopping cart that remembers items as you add them!

Shopping Cart StateGraph Flow (click to expand)
Start
Add
Apple
State:
items: ['apple']
total:
Add
Banana
State:
items: ['apple','banana']
total:
Checkout
State:
items: ['apple','banana']
total:
status: 'paid'
End
State persists and accumulates across all nodes!
Core StateGraph Concepts (click to expand)
TypedDict State
Define your state structure for type safety
Persistence
State carries forward through all nodes
Accumulation
Nodes add to existing state values
Partial Updates
Only update fields you need to change
📝 Try It Yourself:
$ python /root/code/task3/stategraph_demo.py
Run the shopping cart example to see state persistence in action!


 python stategraph_demo.py

🛒 STATEGRAPH DEMO - Shopping Cart
========================================

Building StateGraph workflow...

Initial State: {'items': [], 'total': 0.0, 'status': 'pending'}

Executing workflow...

Step 1: Adding apple ($5) to cart...
  → State: items=['apple'], total=$5.0

Step 2: Adding banana ($3) to cart...
  → State: items=['apple', 'banana'], total=$8.0

Step 3: Processing checkout...
  → Final items: ['apple', 'banana']
  → Final total: $8.0

========================================
✅ FINAL STATE:
  Items: ['apple', 'banana']
  Total: $8.0
  Status: paid

💡 Key Insights:
  • State persisted across all nodes
  • Each node added to the state
  • Previous values were preserved
