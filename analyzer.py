import os
from openai import OpenAI
from pydantic import ValidationError
from models import JobPost
import json

client = OpenAI(
    api_key = os.getenv("GROQ_API_KEY"),
    base_url = "https://api.groq.com/openai/v1",
)

def analyze_jobPost(text: str) -> JobPost:
    prompt = f"""
    You are a job post analyzer. Your task is to analyze the following job post and extract the relevant information into a structured format. The job post is as follows:
    {text}
    Please provide the extracted information in the following JSON format:
    {{
        "title": "Job Title",
        "skills": ["Skill1", "Skill2", ...],
        "nice_to_have_skills": ["Skill1", "Skill2", ...] or null,
        "company": "Company Name" or null,
        "location": "Location" or null,
        "work_mode": "on-site" | "remote" | "hybrid" or null,
        "years_of_experience": Number of years of experience required or null,
        "salary": "Salary details" or null,
        "working_hours": "Working hours" or null
    }}
    Return only the JSON object. Do not use code fences or add any other text.

    Rules:
    Experience: use the minimum of a range, 0 if new graduates are accepted, and null if it isn't mentioned.
    Skills: all the core skills required for the role.
    Nice to have skills: skills that are not required but would be beneficial.
    Everything else: use only what the listing says, and don't add or guess anything.
    """
    response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[{"role": "user", "content": prompt}],
    response_format={"type": "json_object"}
)
    reply = response.choices[0].message.content
    return parse_reply(reply)
def parse_reply(reply: str) -> JobPost:
    try:
        return JobPost.model_validate(json.loads(reply))
    except(ValidationError, json.JSONDecodeError) as e:
        raise ValueError(f"Failed to parse reply: {e}")
    


if __name__ == "__main__":
    job_post_text = """
   ob Title: Associate Machine Learning Engineer
Department: Engineering / AI

Location: On-Site — NSTP, H-12, Islamabad

About ImagineArt
We're redefining how the world creates and designs.

ImagineArt is one of the fastest-growing GenAI companies in the world: profitable yet frugal, with zero outside funding, and a 100+ person team across Islamabad and San Francisco.

$50M+ ARR

3M+ monthly active users, 30M+ users across web and mobile

Trusted by global FMCG and fashion brands, including Unilever and Khaadi

50+ leading AI models in one workspace; enterprises cut production time by up to 90%

Built our own image models; ImagineArt 1.5 ranked #4 globally for photorealism at launch

No funding. No shortcuts. Just a sharp, driven team building one of the strongest GenAI products in the world, and we're just getting started.

If you want to build something that truly matters, work with exceptionally smart people, and grow at a pace most companies never experience, ImagineArt is the place.

About The Role
We are looking for an Associate Machine Learning Engineer who is passionate about building intelligent systems and working with modern machine learning technologies.

You will work alongside experienced ML engineers and researchers to develop, experiment with, optimize, and deploy machine learning models powering our AI products.

This role is ideal for someone with a strong foundation in machine learning, good programming skills, and a genuine interest in Generative AI, deep learning, and large-scale AI systems.

You won't just be working with existing models or running notebooks. You'll get hands-on experience building actual ML pipelines, experimenting with model architectures, improving inference performance, and taking ML solutions from experimentation to production.

What You'll Do
Machine Learning & Model Development

Develop, train, evaluate, and improve machine learning models for real-world applications.

Work with deep learning architectures and modern ML frameworks.

Assist in implementing and experimenting with neural networks, transformers, and generative models.

Perform data preprocessing, feature engineering, model evaluation, and error analysis.

Experiment with different model architectures, training configurations, and hyperparameters.

Generative AI & Deep Learning

Explore and work with modern Generative AI technologies, including diffusion models, transformers, and LLMs.

Understand and experiment with architectures behind image, video, and other generative AI systems.

Work with pretrained models and adapt them for specific product requirements.

Explore techniques such as fine-tuning, transfer learning, LoRA, and other model optimization approaches.

Stay updated with recent ML research and identify techniques that can improve our products.

ML Engineering & Deployment

Build and maintain ML training and inference pipelines.

Work with PyTorch and other machine learning frameworks to implement and optimize models.

Assist in deploying models into production environments.

Optimize inference latency, GPU utilization, and memory consumption.

Collaborate with backend engineers to integrate ML models into scalable production systems.

Write clean, modular, and maintainable Python code.

Research & Experimentation

Read and understand relevant research papers and translate useful ideas into working implementations.

Run experiments, analyze results, and document findings.

Benchmark models against performance, quality, and efficiency metrics.

Identify opportunities to improve existing models and ML workflows.

What We're Looking For
Bachelor's degree in Computer Science, Artificial Intelligence, Data Science, or a related field. Must Have

0–2 years of experience in Machine Learning, Deep Learning, or relevant practical projects. Must Have

Strong programming skills in Python. Must Have

Good understanding of fundamental Machine Learning concepts, including supervised and unsupervised learning, model evaluation, and optimization. Must Have

Hands-on experience with PyTorch or TensorFlow. Must Have

Understanding of neural networks, backpropagation, gradient descent, and common deep learning architectures. Must Have

Familiarity with NumPy, Pandas, and Scikit-learn. Must Have

Understanding of CNNs, Transformers, or other deep learning architectures. Must Have

Experience implementing ML projects beyond basic tutorials or coursework. Must Have

Familiarity with Git, Linux, and basic software development practices. Good to Have

Exposure to Generative AI, LLMs, diffusion models, or computer vision. Good to Have

Familiarity with Hugging Face, pretrained models, and model fine-tuning. Good to Have

Understanding of CUDA, GPU computing, or model inference optimization. Good to Have

Experience reading and implementing research papers. Good to Have

Strong problem-solving skills and willingness to experiment, learn, and build.

Why Join ImagineArt
Work on innovative AI products used by creators around the world.

Get hands-on exposure to real-world Generative AI systems and production ML infrastructure.

Learn directly from experienced engineers working on challenging AI problems.

Work with modern GPUs, ML frameworks, and cutting-edge AI technologies.

Take ownership of meaningful projects and see your work impact millions of users.

Grow in an environment that encourages experimentation, research, and engineering excellence.

Company Culture
Impact: Build and improve AI products that are shaping the future of creativity.

Team: Work alongside a passionate, technically strong, and ambitious engineering team.

Growth: Learn rapidly, experiment with new technologies, and take ownership of challenging problems.

Not a fit if…
You need a full spec before you start
You've never shipped something real people used
You'd rather debate the stack than ship
    """
    job_post = analyze_jobPost(job_post_text)
    print(job_post)
    