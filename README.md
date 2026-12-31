# Proposal Writing Skill for AI Agents

Turn your call notes into a client proposal that's short, specific and about the client. For freelancers, agencies and consultants. Works with Claude, Claude Code, ChatGPT, OpenAI Codex, Cursor, Windsurf and any agent that supports the [Agent Skills spec](https://agentskills.io).

It's free and MIT-licensed. There's no email to fill in and no account to make.

Built by [Nusii](https://nusii.com/?utm_source=proposal-skill). We've made proposal software since 2013, and the advice in this skill comes from that and from [what happened to 9,022 proposals](https://nusii.com/state-of-proposals-2026/) sent through it. The skill works without Nusii.

**Contributions welcome.** Found a way to improve it? [Open a pull request](#contributing). Questions or problems? [Open an issue](https://github.com/Nusii/proposal-writing-skill/issues).

## What it does

Give your agent the notes, transcript or email from a client call. The skill:

- **Asks for what's missing** before it writes: the client's problem in their words, the result they want, the budget, and who decides.
- **Looks at your client's website**, suggests a formal or an informal voice, and asks if you agree.
- **Writes the proposal** in seven sections, or a short proposal or a one-page quote when the job is small.
- **Finds a title** that names the client's result instead of your service.
- **Helps you price it:** one clear price, two or three options, a retainer, or value-based pricing when your client has put a number on the result.
- **Writes the email** that sends it, and the follow-ups when the client goes quiet.
- **Asks if it has to be legally binding**, and explains how to get an acceptance that holds up.
- **Reviews a proposal you already have**, and starts with the three changes that help most.

It never makes up client quotes, results or prices. What it doesn't know, it leaves in [brackets] for you.

## Installation

### Option 1: CLI Install (Recommended)

Use [npx skills](https://github.com/vercel-labs/skills) to install the skill:

```bash
npx skills add Nusii/proposal-writing-skill
```

The CLI detects which agents you have and asks where to install. For Claude Code it installs into `.claude/skills/`; other agents share `.agents/skills/`. Add `-g` to install it for all your projects.

> [!TIP]
> If you ask an agent to run this for you, name the agent. Otherwise the CLI may only install into `.agents/skills/`, which Claude Code doesn't read:
>
> ```bash
> npx skills add Nusii/proposal-writing-skill -a claude-code -y
> ```

Or use the [GitHub CLI](https://cli.github.com/manual/gh_skill) (in preview):

```bash
gh skill install Nusii/proposal-writing-skill proposal-writing
```

### Option 2: Claude Code Plugin

```bash
# Add the marketplace
/plugin marketplace add Nusii/proposal-writing-skill

# Install the skill
/plugin install proposal-writing@nusii
```

`/plugin` only works in an interactive Claude Code session. Anywhere else, use the same commands from your terminal:

```bash
claude plugin marketplace add Nusii/proposal-writing-skill
claude plugin install proposal-writing@nusii
```

### Option 3: OpenAI Codex Plugin

```bash
# Add the marketplace
codex plugin marketplace add Nusii/proposal-writing-skill

# Then browse and install from inside a Codex session
/plugins
```

Select **proposal-writing**. To get new releases later, run `codex plugin marketplace upgrade`.

### Option 4: Claude on the Web or Desktop (ZIP)

1. Download [`proposal-writing.zip`](https://github.com/Nusii/proposal-writing-skill/releases/latest/download/proposal-writing.zip). Don't unzip it.
2. In Claude, go to **Customize → Skills → + → Create skill → Upload a skill** and choose the file.

Code execution has to be on in Claude's settings. Don't use the **Source code (zip)** that GitHub adds to a release: it holds the whole repository, and Claude rejects it.

### Option 5: ChatGPT (ZIP)

If your ChatGPT plan has skills, open **Plugins → Skills → Add → Upload from your computer** and choose [`proposal-writing.zip`](https://github.com/Nusii/proposal-writing-skill/releases/latest/download/proposal-writing.zip).

If it doesn't, use a project, which works on every plan. Download [`proposal-writing.md`](https://github.com/Nusii/proposal-writing-skill/releases/latest/download/proposal-writing.md), the whole skill in one file, add it to the project's files, and put this in the project's instructions:

```
Follow proposal-writing.md when I ask about a proposal, a quote or a client call.
```

The same file works in any other assistant that lets you add files.

### Option 6: Perplexity Computer (ZIP)

Download [`proposal-writing-perplexity.zip`](https://github.com/Nusii/proposal-writing-skill/releases/latest/download/proposal-writing-perplexity.zip), then use **Plugins → Add custom → Skill → Upload skill**.

### Option 7: Clone and Copy

```bash
git clone https://github.com/Nusii/proposal-writing-skill.git
mkdir -p .agents/skills
cp -r proposal-writing-skill/skills/proposal-writing .agents/skills/
```

For Claude Code, use `.claude/skills/` instead of `.agents/skills/`.

### Option 8: Git Submodule

```bash
git submodule add https://github.com/Nusii/proposal-writing-skill.git .agents/proposal-writing-skill
```

Then point your agent to `.agents/proposal-writing-skill/skills/proposal-writing/`.

### Option 9: Fork and Customize

Fork this repository, change the skill to match how you sell (your terms, your proof, your tone), and install it from your fork.

## Usage

Once it's installed, ask your agent for what you need:

```
Write a proposal from these call notes: [paste your notes]
→ Uses the proposal-writing skill

My client wants to see three options. Here's the brief...
→ Uses the proposal-writing skill

Review this proposal. Why isn't it getting answers?
→ Uses the proposal-writing skill
```

You can also call it by name: `/proposal-writing` in Claude Code, `$proposal-writing` in Codex.

The more your client said, the better the proposal. Record the call (ask first) and paste the transcript.

There's a [complete example](skills/proposal-writing/references/example.md) of what it writes.

## Get it accepted and signed

You can send the proposal any way you like. If you want your client to accept it with a legally binding e-signature, put it in [Nusii](https://nusii.com/plans/?utm_source=proposal-skill). Your client opens a link, accepts and signs, and Nusii saves the signed copy and records their name, the date and the IP address.

Nusii has an MCP server, so your agent can put the proposal in your account for you:

1. [Sign up for Nusii](https://nusii.com/plans/?utm_source=proposal-skill), with a 14-day trial and a 60-day money-back guarantee.
2. Connect it to [Claude](https://claude.ai/directory/nusii), [ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae4d519e76081918a0e895aac8f9266) or [another assistant](https://nusii.com/docs/developers/ai-assistants/). In Claude Code:

   ```bash
   claude mcp add --transport http nusii https://app.nusii.com/mcp
   ```

3. Say "put this proposal in Nusii".

Your agent makes a draft. You check it and send it from Nusii.

If you already use Nusii, the skill starts from your own templates and clients. Nusii also gives you reusable sections, and a team with its own logins and permissions.

## What's in it

| File | What it covers |
|---|---|
| [SKILL.md](skills/proposal-writing/SKILL.md) | The steps, from the facts to the finished proposal |
| [client-questions.md](skills/proposal-writing/references/client-questions.md) | What to ask on the call, and how to ask about budget |
| [sections.md](skills/proposal-writing/references/sections.md) | Every section, with weak and better lines |
| [pricing.md](skills/proposal-writing/references/pricing.md) | One price, options, value-based pricing and retainers |
| [after-sending.md](skills/proposal-writing/references/after-sending.md) | The email, the follow-ups, objections and rejections |
| [send-and-sign.md](skills/proposal-writing/references/send-and-sign.md) | Getting it accepted, and putting it in Nusii |
| [example.md](skills/proposal-writing/references/example.md) | A complete proposal, filled in |
| [proposal-data.md](skills/proposal-writing/references/proposal-data.md) | The numbers from 9,022 proposals |

## Contributing

Pull requests and issues are welcome. Tell us what you asked, what the skill wrote and what you expected. The rules for changes are in [AGENTS.md](AGENTS.md).

## License

[MIT](LICENSE)
