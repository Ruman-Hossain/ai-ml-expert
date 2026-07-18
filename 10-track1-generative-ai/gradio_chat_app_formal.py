
import gradio as gr
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage

llm = ChatOllama(model="qwen2.5:0.5b", temperature=0.3)

def chat_fn(message, history):
    messages = []
    for turn in history:
        messages.append(HumanMessage(content=turn[0]))
        if turn[1]:
            messages.append(AIMessage(content=turn[1]))
    messages.insert(0, HumanMessage(content="You must always respond in a formal, professional tone."))
    messages.append(HumanMessage(content=message))

    response = llm.invoke(messages)
    return response.content

demo = gr.ChatInterface(
    fn=chat_fn,
    title="Local LLM Chat (Ollama + Gradio)",
    description="Chatting with qwen2.5:0.5b running locally via Ollama",
)

if __name__ == "__main__":
    demo.launch()
