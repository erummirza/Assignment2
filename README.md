# Messy text to JSON -Job Post Extractor

## Flow of Application
 application reads the job description from the command line, and reads extraction instructions from prompts/extract.txt.


The AI generates the JSON first. Then Pydantic validates the AI response. If validation fails, the application sends the validation error back to the AI and retries, up to three attempts. and save in json format

## AI used 
 Groq API
 pydantic for validation 

## Response from AI 
 Response is saved in json in samples folder  7 different responses

## System tries 3  time as per loop

## Test Cases

Under it, list the five sample descriptions and two edge cases. You can also mention the corresponding output filenames:
- sample1.json to sample5.json
- edge_case_empty.txt
- edge_case_junk.json

## Commands to run 
uv run extract.py "We are looking for a Senior .NET Developer with 5 years of experience. Skills required include C#, ASP.NET Core, SQL Server and REST APIs. This is a fully remote position. Salary is PKR 250,000 per month." 1> samples/sample1.json

uv run extract.py "We need a Python Developer with 3 years of experience. Skills include Python and Django." 1> samples/sample2.json

uv run extract.py "Hiring a React Developer. Skills include React, JavaScript and Node.js. This is a fully remote position." 1> samples/sample3.json

uv run extract.py "We are hiring a Java Developer with 5 years of experience. Skills include Java, Spring Boot and PostgreSQL. This is an on-site position." 1> samples/sample4.json

uv run extract.py "Junior QA Engineer required. Fresh graduates are welcome. Skills include manual testing and Selenium. Hybrid work arrangement." 1> samples/sample5.json

uv run extract.py "" 2> samples/edge_case_empty.txt

uv run extract.py "Hello xyz 123 random text" 1> samples/edge_case_junk.json

## loom video link
https://www.loom.com/share/d641c70ca74447c0ab4242a42de2bdbd