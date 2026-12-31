# LANGCHAIN INTERVIEW PREPRATION
---

## FOUNDATION

#### Q1> What is Langchain, ands what problems does it solve when building LLM powered application??

Ans. Langchain is a application devlopment framework for a building software around LLM.
    and it doesn't make LLM intlegent by itself.
    it just give the resulable components, prompts, model connection etc.


#### Q2> What are the main building block of a LangChain application??

Ans. the main building blocks are, 

    (1) models 
    (2) Prompts
    (3) structure output schema
    (4) Runnables   
    (5) Document loders
    (6) Text Splitter
    (7) Embeddings
    (8) Tools
    (9) Retrivals
    (10) Application state
    (11) Memorys

#### Q3> Why we used calling langchain insted of calling an LLM Provider SDK directly?

Ans. If my application is simple and single model call then i may prefer to call LLM provider directly because it has less abstraction 
     and fewer moving parts

Langchai become usefull when your application become composition, provider flexibility, Retrival, tools calling, etc.


#### Q4> When would you deliberately choose not to used langchain??

Ans. i am not choosen langchain when problem are small enough and framework add extra complexility to solve

#### Q4> How does langchain support applications that need to work multiple LLM providers??

Ans. LLM provides standarided models interfaces so application code intract with multiple models provider through common abstraction


---


## PROMPTS AND MODELS

#### Q1> How do prompts templates work in Langchain, and why they are preferable to hard code prompts??

Ans. Prompt template seprate the prompt structure from the value supplyed at run times,
insted of creqating large script many times. i define the instructions onces and provide variable such as the user question 
retrive context and conversation history.

the question and context are different but the way we provide to a LLMs is not, based on the sutution prompts was designed 


#### Q2> What is the different between chat model and a completion-style models in Langchain??

Ans. chatmodels are design around sequence of messages, typically with rules such as system prompt, user prompts and assistance prompts

completion-style models treats a input more like a text prompts that should be continue 


#### Q3> How would you configure and swap an LLM or chat model without changing the rest of the application??

Ans. I should isolate model creations in configrution or small factory layer and pass the resulting models into the rest of the piplines
pipline should depends on the model interface not on provider specific construction logic


#### Q4> How does langchain handle structure output, and why is structure output important in production application??

Ans. Structure output means asking a model to return a data that confirm to a define schema insted of relaying on free form text

schema can be represented formate using 
- Pydantic models
- data classes
- JSON Schema

down stream software need predictable data
(Any another LLM can take a input as a first llm response)


#### Q5> What is the difference between asking an LLM to return JSON through prompting and using a structure output mechanism??

Ans. Prompting an LLM with return JSON is an instruction but it is not necessary a relaible contract model may return unusless information also

structure-output it force to LLMs to give answer very precisely and accurate 


---


## LCEL AND RUNNABLES


#### Q1> What is LangChain Expression language(LCEL), and why is it important in modern langchain devlopment??

Ans.