Task 7: Tool Integration - Adding Search Capabilities
What are Tools in LangGraph?
Tools are nodes that interact with external services. They extend your workflow beyond just LLM calls:
Search the web for real-time information
Access databases and APIs
Perform calculations and data processing
DuckDuckGo Search Tool Integration (click to expand)
START
Enhance
Query
Search
Tool 🔧
Summarize
Results
END
API
External Service
No API Key Required!
Why DuckDuckGo? (click to expand)
✅ Free - No API key required
✅ Simple - Easy to integrate
✅ Reliable - Works consistently
✅ Private - Doesn't track searches
📝 Try It Yourself:
$ python /root/code/task7/tools_demo.py

ython tools_demo.py

🔧 TOOL INTEGRATION DEMO - DuckDuckGo Search
========================================

🏗️ Building tool-integrated workflow...

========================================
🚀 RUNNING TOOL INTEGRATION TESTS
========================================

🔎 Testing: 'What is LangGraph used for?'
----------------------------------------

🎯 Enhance Query Node
   Original query: 'What is LangGraph used for?'
   Enhanced query: 'What is LangGraph used for in natural language processing and knowledge graph applications?'

🦆 Search Tool Node (DuckDuckGo)
   Searching for: 'What is LangGraph used for in natural language processing and knowledge graph applications?'
Impersonate 'safari_15.3' does not exist, using 'random'
   → Found result 1: LangGraph vs. Knowledge Graph: Understanding Their...
   → Found result 2: LangGraph Tutorial: What Is LangGraph and How to U...
   → Found result 3: LangGraph 101: Let's Build A Deep Research Agent...

📝 Summarize Node
   → Generated summary (357 chars)

📤 Format Output Node

==================================================
🔍 SEARCH RESULTS
==================================================
Query: What is LangGraph used for?
Enhanced: What is LangGraph used for in natural language processing and knowledge graph applications?

Results Found: 3

Summary:
LangGraph is a framework and library within the LangChain ecosystem designed to manage and coordinate multiple large language model (LLM) agents. It uses graph structures to represent and execute complex, nonlinear workflows involving language constructs, making it useful for tasks in natural language processing and building sophisticated agentic systems.
==================================================

✅ Search completed successfully

🔎 Testing: 'How to build AI agents?'
----------------------------------------

🎯 Enhance Query Node
   Original query: 'How to build AI agents?'
   Enhanced query: 'How to build autonomous AI agents for task automation using machine learning and reinforcement learning techniques'

🦆 Search Tool Node (DuckDuckGo)
   Searching for: 'How to build autonomous AI agents for task automation using machine learning and reinforcement learning techniques'
   → Found result 1: How to Build Autonomous AI Agents – Frameworks, To...
   → Found result 2: How to Build Autonomous AI Agents: A Step-By-Step ...
   → Found result 3: The Complete Beginners Guide To AI Agents (Autonom...

📝 Summarize Node
   → Generated summary (633 chars)

📤 Format Output Node

==================================================
🔍 SEARCH RESULTS
==================================================
Query: How to build AI agents?
Enhanced: How to build autonomous AI agents for task automation using machine learning and reinforcement learning techniques

Results Found: 3

Summary:
To build AI agents, start by selecting an appropriate AI model such as neural networks, decision trees, or reinforcement learning. Utilize popular open-source libraries like Hugging Face Transformers, PyTorch, and TensorFlow to implement machine learning, natural language processing, and deep learning capabilities. Training the model involves teaching it to recognize patterns, make predictions, and automate tasks. Notably, simply wrapping a large language model (LLM) within a loop can create an autonomous agent capable of reasoning, planning, learning, and memory, showcasing the inherent flexibility and power of these models.
==================================================

✅ Search completed successfully

🔎 Testing: 'DuckDuckGo search API'
----------------------------------------

🎯 Enhance Query Node
   Original query: 'DuckDuckGo search API'
   Enhanced query: 'DuckDuckGo search API integration developer documentation Python JSON response rate limits free usage SDK'

🦆 Search Tool Node (DuckDuckGo)
   Searching for: 'DuckDuckGo search API integration developer documentation Python JSON response rate limits free usage SDK'
   → Found result 1: Simple client for duckduckgo API web search with r...
   → Found result 2: duckduckgo-search · PyPI...
   → Found result 3: DuckDuckGo Search API Integration Guide: Step-by-S...

📝 Summarize Node
   → Generated summary (418 chars)

📤 Format Output Node

==================================================
🔍 SEARCH RESULTS
==================================================
Query: DuckDuckGo search API
Enhanced: DuckDuckGo search API integration developer documentation Python JSON response rate limits free usage SDK

Results Found: 3

Summary:
The DuckDuckGo search API allows developers to perform privacy-focused web searches programmatically. Python libraries like DuckDuck Search Library and duckduckgo-search on PyPI offer simple APIs to retrieve search results, including documents, images, news, and translations, with features like rate limiting and domain filtering. Guides are available to help integrate the DuckDuckGo Search API into projects easily.
==================================================

✅ Search completed successfully

========================================
💡 KEY INSIGHTS ABOUT TOOLS
========================================

1. Tools are just special nodes that interact with external services
2. DuckDuckGo is free and requires no API key
3. Tool nodes can fail - always handle errors gracefully
4. Combine tools with LLM nodes for enhanced functionality
5. Tools extend LangGraph's capabilities beyond just LLM calls


🎨 Tool Node Pattern:

def tool_node(state):
    # 1. Extract parameters from state
    # 2. Call external tool/API
    # 3. Process results
    # 4. Return state updates
    return {"tool_results": results}


✅ Completion marker saved to /root/tools-complete.txt

root@controlplane ~/code/task7 via 🐍 v3.12.3 (venv) ➜  