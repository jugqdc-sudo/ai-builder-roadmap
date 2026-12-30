<div align="center">

# Become an AI Builder in 2027

**No courses. 10 things to build, from your first web page to a robot arm.**

### [Open the roadmap](https://jugqdc-sudo.github.io/ai-builder-roadmap/)

<img src="assets/cover.png" width="420" alt="A Complete Roadmap to Become an AI Builder in 2027">

</div>

Every stage ends with something that works. You get four checks to tick off, a few GitHub repos to lean on, and a prompt that starts the project in your coding agent.

## The map

| | Build | What you end up with |
|---|---|---|
| 1 | [Put a page on the internet](#1-put-a-page-on-the-internet) | A personal page with your own address, live for anyone to open. |
| 2 | [Make a bot that answers you](#2-make-a-bot-that-answers-you) | A Telegram bot that does one useful job every day. |
| 3 | [Give an app users and memory](#3-give-an-app-users-and-memory) | An app people sign in to, where their data is still there tomorrow. |
| 4 | [Put a model inside your app](#4-put-a-model-inside-your-app) | A feature in your app that reads, writes or decides with AI. |
| 5 | [Teach it your own documents](#5-teach-it-your-own-documents) | Ask your notes a question and get an answer that shows its source. |
| 6 | [Build an agent that finishes a job](#6-build-an-agent-that-finishes-a-job) | Give it a goal. It plans, uses tools and checks its own work. |
| 7 | [Give your agent hands](#7-give-your-agent-hands) | It opens a browser, clicks around and uses the tools you made. |
| 8 | [Prove that it works](#8-prove-that-it-works) | A test your agent has to pass every time you change it. |
| 9 | [Run your own model](#9-run-your-own-model) | A model on your computer, then one trained on your examples. |
| 10 | [Put it in a robot](#10-put-it-in-a-robot) | An arm that learns a job from watching you do it. |

## How to use it

1. Start at the first stage you can't do yet.
2. Paste the prompt into your coding agent.
3. Tick the four checks. Then move on.

Fork this repo to keep your own checkmarks. Or use [the site](https://jugqdc-sudo.github.io/ai-builder-roadmap/): it has copy buttons and remembers your progress.

## What it costs

All 24 repos here are public on GitHub. Some coding agents and model APIs cost money. Stage 9 runs on your own computer. Stage 10 starts in simulation, so you can try it before buying parts for the arm.

## Stages

### 1. Put a page on the internet

A personal page with your own address, live for anyone to open.

- [ ] Install a coding agent and git
- [ ] Describe the page, then change it three times
- [ ] Push the code to GitHub
- [ ] Send the live link to a friend

| Repo | Why |
|---|---|
| [firstcontributions/first-contributions](https://github.com/firstcontributions/first-contributions) | Your first commit and pull request, step by step |
| [shadcn-ui/ui](https://github.com/shadcn-ui/ui) | Clean buttons, forms and cards you can copy in |

**Paste this into your coding agent**

```text
Build me a one-page personal site in plain HTML and CSS. Ask me three questions about myself first. Make it look good on a phone, then show me how to put it online for free, one step at a time.
```

### 2. Make a bot that answers you

A Telegram bot that does one useful job every day.

- [ ] Create a bot with BotFather
- [ ] Reply to a message
- [ ] Send yourself something on a schedule
- [ ] Keep the token out of your code

| Repo | Why |
|---|---|
| [python-telegram-bot/python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot) | The library, with ready examples to copy |
| [astral-sh/uv](https://github.com/astral-sh/uv) | Sets up Python without the usual pain |

**Paste this into your coding agent**

```text
Build a Telegram bot in Python with python-telegram-bot, managed with uv. It should message me every morning with one useful thing I choose. Read the token from a .env file and add that file to .gitignore.
```

### 3. Give an app users and memory

An app people sign in to, where their data is still there tomorrow.

- [ ] Add sign in
- [ ] Save and load one kind of record
- [ ] Check that one user can't read another user's data
- [ ] Get three real people to try it

| Repo | Why |
|---|---|
| [supabase/supabase](https://github.com/supabase/supabase) | Database, sign in and file storage in one place |
| [practical-tutorials/project-based-learning](https://github.com/practical-tutorials/project-based-learning) | More projects to copy, sorted by language |

**Paste this into your coding agent**

```text
Build a small web app with Supabase sign in and one table. Turn on row level security, then write a test that proves user A cannot read user B's rows. Explain each step before you do it.
```

### 4. Put a model inside your app

A feature in your app that reads, writes or decides with AI.

- [ ] Call a model from your code
- [ ] Stream the answer to the screen
- [ ] Get back structured data, not just text
- [ ] Set a spending limit

| Repo | Why |
|---|---|
| [openai/openai-cookbook](https://github.com/openai/openai-cookbook) | Working recipes for calling a model |
| [vercel/ai](https://github.com/vercel/ai) | Streaming chat for web apps |
| [microsoft/generative-ai-for-beginners](https://github.com/microsoft/generative-ai-for-beginners) | 21 lessons from zero |

**Paste this into your coding agent**

```text
Add one AI feature to this app: the user pastes messy text and gets back clean structured data. Stream the response, validate it against a schema, keep the API key on the server and log what each call costs.
```

### 5. Teach it your own documents

Ask your notes a question and get an answer that shows its source.

- [ ] Load 20 of your own files
- [ ] Find the right passage for a question
- [ ] Show the source next to every answer
- [ ] Make it say “I don't know”

| Repo | Why |
|---|---|
| [run-llama/llama_index](https://github.com/run-llama/llama_index) | Connects your documents to a model |
| [NirDiamant/RAG_Techniques](https://github.com/NirDiamant/RAG_Techniques) | What to try when the answers are bad |

**Paste this into your coding agent**

```text
Build a tool that answers questions from the files in ./docs. Every answer must quote the passage it used and name the file. If the files don't contain the answer, it must say so. Write five test questions, two of them with no answer in the files.
```

### 6. Build an agent that finishes a job

Give it a goal. It plans, uses tools and checks its own work.

- [ ] Write the loop yourself once, with no framework
- [ ] Give it two tools
- [ ] Make it check the result before it stops
- [ ] Cap its steps and its budget

| Repo | Why |
|---|---|
| [microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners) | 18 lessons on building agents |
| [huggingface/agents-course](https://github.com/huggingface/agents-course) | A full course with exercises |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | For when your own loop gets messy |

**Paste this into your coding agent**

```text
Write a minimal agent loop in one Python file, with no framework. Give it two tools: read a file and run a test. It must stop when the test passes or after 10 steps, and print every decision it makes.
```

### 7. Give your agent hands

It opens a browser, clicks around and uses the tools you made.

- [ ] Write your own MCP server
- [ ] Connect it to your coding agent
- [ ] Let the agent use a browser
- [ ] Make it ask you before anything it can't undo

| Repo | Why |
|---|---|
| [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk) | Write a tool any agent can use |
| [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) | Hands for the browser |
| [browser-use/browser-use](https://github.com/browser-use/browser-use) | Agents that do whole tasks on websites |

**Paste this into your coding agent**

```text
Build an MCP server in Python with one tool that does something I do by hand every week. Ask me what that is first. Then connect it here and use it. Anything that sends, pays or deletes must ask me before it runs.
```

### 8. Prove that it works

A test your agent has to pass every time you change it.

- [ ] Collect 20 real inputs
- [ ] Write down what a good answer is
- [ ] Run the test before and after a change
- [ ] Save every failure as a new test

| Repo | Why |
|---|---|
| [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | Tests prompts, agents and document search |
| [anthropics/skills](https://github.com/anthropics/skills) | Turn what you learned into a skill the agent reuses |

**Paste this into your coding agent**

```text
Set up promptfoo for this project. Build a test set of 20 real inputs with me, including five that should fail or be refused. Run it, show me the worst three results and fix only those.
```

### 9. Run your own model

A model on your computer, then one trained on your examples.

- [ ] Chat with a local model, offline
- [ ] Swap it into your app from stage 4
- [ ] Fine-tune a small one in a free notebook
- [ ] Test it against the original

| Repo | Why |
|---|---|
| [ollama/ollama](https://github.com/ollama/ollama) | Local models with one command |
| [unslothai/unsloth](https://github.com/unslothai/unsloth) | Fine-tuning, with free notebooks |
| [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch) | How a model works, built line by line |

**Paste this into your coding agent**

```text
Check my computer's memory and free disk space, then suggest an Ollama model that fits, and tell me its size before downloading anything. After that, switch this app to the local model and compare it with the old one on the same 20 inputs.
```

### 10. Put it in a robot

An arm that learns a job from watching you do it.

- [ ] Train a policy in simulation, with no hardware
- [ ] Print and build the arm
- [ ] Record yourself doing the task
- [ ] Let the arm do it alone

| Repo | Why |
|---|---|
| [huggingface/lerobot](https://github.com/huggingface/lerobot) | Record, train and run, all in one library |
| [TheRobotStudio/SO-ARM100](https://github.com/TheRobotStudio/SO-ARM100) | Open plans and parts list for the arm |

**Paste this into your coding agent**

```text
Set up LeRobot on this computer and follow its simulation docs. I have no robot yet. Tell me which steps need a GPU before you start, then evaluate a ready-made policy in simulation and save the video.
```

## Suggest a repo

Know a better repo for a stage? Open an issue or a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE) for the text and code. The beaver engraving is by Pearson Scott Foresman, in the public domain, via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Beaver_1_(PSF)(retouched)(transparent).png). The Archivo font is under the [SIL Open Font License](https://github.com/Omnibus-Type/Archivo). This roadmap is not affiliated with any project it lists.
