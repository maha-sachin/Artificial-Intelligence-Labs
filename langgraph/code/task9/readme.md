Task 9: Build Your Research Assistant 🤖
🎯 Final Project: Combine Everything!
Time to build a complete Research Assistant using all the LangGraph concepts you've learned:
✅ StateGraph - Workflow management
✅ Nodes - Processing steps
✅ Edges & Routing - Flow control
✅ Loops - Iterative refinement
✅ Tools - DuckDuckGo search
✅ Memory - State accumulation
🏗️ Research Assistant Architecture
START
Input
Process
Generate
Questions
Search
Tool 🔧
Analyze
Results
Router
Generate
Report
END
good
need more
💾 Accumulating State
• Questions: List[str]
• Results: List[str]
• Findings: List[str]
Max 3
Interactive Streamlit Version (click to expand)
✨ Web Interface Available!
Experience the Research Assistant with an interactive web UI! The Streamlit version provides:
Real-time Visualization
Watch nodes execute live with progress tracking
Interactive Controls
Adjust parameters and settings on the fly
Export Options
Download reports as Markdown or JSON
State Inspector
View complete state at any point
🚀 Launch the Web Interface:
# Install Streamlit first
uv pip install streamlit

# Run the web app
streamlit run /root/code/task9/streamlit_app.py
📱 Features:
Visual workflow diagram with active node highlighting
Real-time progress indicators for each step
Tabbed interface for results (Report, Questions, Searches, Findings)
Configuration sidebar with adjustable parameters
Example topics dropdown for quick testing
Complete state viewer for debugging
Export functionality for research reports
🚀 Your Assistant Will:
Accept a research topic
Generate intelligent research questions
Search the web using DuckDuckGo
Analyze and extract key findings
Loop to gather more information if needed
Generate a comprehensive research report
📝 Code Structure Overview (click to expand)
# 1. State Definition
class ResearchState(TypedDict):
    topic: str
    research_questions: List[str]
    search_results: List[str]
    key_findings: List[str]
    iteration: int
    quality_score: float
    final_report: str

# 2. Node Functions
def input_processor_node(state)
def question_generator_node(state)
def search_tool_node(state)  # Uses DuckDuckGo
def analyzer_node(state)
def report_generator_node(state)

# 3. Router Function
def should_continue_research(state) -> Literal["search", "report"]

# 4. Build Workflow
workflow = StateGraph(ResearchState)
workflow.add_nodes(...)
workflow.add_edges(...)
workflow.add_conditional_edges(...)

# 5. Run Assistant
assistant = workflow.compile()
result = assistant.invoke(initial_state)
📝 Run Your Research Assistant:
$ python /root/code/task9/research_assistant.py
Watch your assistant research topics and generate comprehensive reports!
🎉
Congratulations!
You've built a complete AI Research Assistant using LangGraph!
You now understand the power of stateful, graph-based AI workflows.
Next Steps: Customize your assistant, add more tools, or build your own agents!
-----------------------------
Task 9: Build Your Research Assistant 🤖
🎯 Final Project: Combine Everything!
Time to build a complete Research Assistant using all the LangGraph concepts you've learned:
✅ StateGraph - Workflow management
✅ Nodes - Processing steps
✅ Edges & Routing - Flow control
✅ Loops - Iterative refinement
✅ Tools - DuckDuckGo search
✅ Memory - State accumulation
🏗️ Research Assistant Architecture
START
Input
Process
Generate
Questions
Search
Tool 🔧
Analyze
Results
Router
Generate
Report
END
good
need more
💾 Accumulating State
• Questions: List[str]
• Results: List[str]
• Findings: List[str]
Max 3
Interactive Streamlit Version (click to expand)
✨ Web Interface Available!
Experience the Research Assistant with an interactive web UI! The Streamlit version provides:
Real-time Visualization
Watch nodes execute live with progress tracking
Interactive Controls
Adjust parameters and settings on the fly
Export Options
Download reports as Markdown or JSON
State Inspector
View complete state at any point
🚀 Launch the Web Interface:
# Install Streamlit first
uv pip install streamlit

# Run the web app
streamlit run /root/code/task9/streamlit_app.py
📱 Features:
Visual workflow diagram with active node highlighting
Real-time progress indicators for each step
Tabbed interface for results (Report, Questions, Searches, Findings)
Configuration sidebar with adjustable parameters
Example topics dropdown for quick testing
Complete state viewer for debugging
Export functionality for research reports
🚀 Your Assistant Will:
Accept a research topic
Generate intelligent research questions
Search the web using DuckDuckGo
Analyze and extract key findings
Loop to gather more information if needed
Generate a comprehensive research report
📝 Code Structure Overview (click to expand)
# 1. State Definition
class ResearchState(TypedDict):
    topic: str
    research_questions: List[str]
    search_results: List[str]
    key_findings: List[str]
    iteration: int
    quality_score: float
    final_report: str

# 2. Node Functions
def input_processor_node(state)
def question_generator_node(state)
def search_tool_node(state)  # Uses DuckDuckGo
def analyzer_node(state)
def report_generator_node(state)

# 3. Router Function
def should_continue_research(state) -> Literal["search", "report"]

# 4. Build Workflow
workflow = StateGraph(ResearchState)
workflow.add_nodes(...)
workflow.add_edges(...)
workflow.add_conditional_edges(...)

# 5. Run Assistant
assistant = workflow.compile()
result = assistant.invoke(initial_state)
📝 Run Your Research Assistant:
$ python /root/code/task9/research_assistant.py
Watch your assistant research topics and generate comprehensive reports!
🎉
Congratulations!
You've built a complete AI Research Assistant using LangGraph!
You now understand the power of stateful, graph-based AI workflows.
Next Steps: Customize your assistant, add more tools, or build your own agents!
