from langchain_community.tools import Tool, WikipediaQueryRun, DuckDuckGoSearchRun
from langchain_community.utilities import WikipediaAPIWrapper
from datetime import datetime

def save_to_txt(data: str, file_name: str = "research_paper.txt"):
    timestamp = datetime.now().strftime('%Y-%m-%d %H-%M-%S')
    formatted_text = f'---Research Output---\nTimestamp: {timestamp}\n\n{data}\n\n'
    
    with open(file_name, 'a', encoding='utf-8') as file:
        file.write(formatted_text)
        
    return f'Data successfully saved to {file_name} at {timestamp}'

save_tool = Tool(
    name="save_to_txt",
    func=save_to_txt,
    description='Saves the research output to a text file with a timestamp.'
)

search_tool = DuckDuckGoSearchRun()

wikipedia_wrapper = WikipediaAPIWrapper(
    top_k_results=3,
    doc_content_chars_max=1000
)

wikipedia_tool = WikipediaQueryRun(
    api_wrapper=wikipedia_wrapper
)