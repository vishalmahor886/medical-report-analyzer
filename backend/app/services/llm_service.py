from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
import os
from dotenv import load_dotenv
load_dotenv()


llm = HuggingFaceEndpoint(
    repo_id='google/flan-t5-base',
    huggingfacehub_api_token=os.getenv('ACCESS_TOKEN_HUGGINGFACE'),
    task='text-generation'
)
def analyze_medical_report(text, xray_result):
    try:
        prompt = PromptTemplate(
        input_variables=["text", "xray_result"],
        template="""
You are a medical AI assistant.

Analyze this report:

TEXT:
{text}

Give:
1. Summary
2. Abnormal findings
3. Possible conditions
4. Risk level
5. Recommendations

IMPORTANT: Do not give final diagnosis.
    """
    )

        chain = prompt | llm 

        result = chain.invoke({"text":text})

        return result
    except Exception as e:
        return str(e) 