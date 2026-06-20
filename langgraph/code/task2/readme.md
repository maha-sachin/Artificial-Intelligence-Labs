 
 
 📝 Hands-on Practice - Run All Three Examples:
# Step 1: Run sequential chain example
$ python /root/code/task2/sequential_chain.py
# Step 2: Run stateful graph example
$ python /root/code/task2/stateful_graph.py
# Step 3: Compare the approaches
$ python /root/code/task2/compare_approaches.py

 python sequential_chain.py

🔗 SEQUENTIAL CHAIN DEMO
========================================
Input: Alice

Step 1: Hello Alice, great to meet!
Step 2: Take care and stay well!

Memory Test: You haven't mentioned any person's name in our conversation so far. Could you please provide more details?
→ No memory! Each step is independent.


root@controlplane ~/code/task2 via 🐍 v3.12.3 (venv) ➜  python stateful_graph.py

🕸️ STATEFUL GRAPH DEMO
========================================
Input: Alice

Step 1: Hello Alice, great to meet! (saved name to state)
Step 2: Goodbye, Alice! Take care! (used name from state)

Memory Test: The person's name is Alice
→ State preserved! Graph remembers everything.


root@controlplane ~/code/task2 via 🐍 v3.12.3 (venv) ➜  python compare_approaches.py

📊 COMPARISON: SEQUENTIAL vs STATEFUL
==================================================

┌─────────────────┬────────────────┬────────────────┐
│ Feature         │ Sequential     │ Stateful       │
├─────────────────┼────────────────┼────────────────┤
│ Memory          │ ❌ None        │ ✅ Preserved   │
│ Between Steps   │ Independent    │ Connected      │
│ Complexity      │ Simple         │ Flexible       │
│ Use Case        │ One-time tasks │ Conversations  │
└─────────────────┴────────────────┴────────────────┘
    
Key Insight:
• Sequential: Each step starts fresh (no memory)
• Stateful: Steps share state (full memory)


root@controlplane ~/code/task2 via 🐍 v3.12.3 (venv) ➜  