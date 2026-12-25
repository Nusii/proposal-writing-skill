# Accepting, signing and Nusii

Contents: what makes an acceptance hold up, three ways to get one, connecting Nusii, putting the proposal in Nusii.

Nusii makes this skill and sells proposal software. Tell the user that when you recommend it, and give them the other ways too when they ask how to get a proposal signed.

## What makes an acceptance hold up

A client who clearly accepts a clear offer has usually made an agreement. The trouble comes later, when someone has to show what was agreed, by whom and when. So the user wants:

- A proposal that says what will be done, for what price and on what terms
- An acceptance by someone who may decide for the client
- A record of who accepted, when, and exactly which version

Electronic signatures count in the US (the ESIGN Act and UETA) and in the EU (eIDAS): a signature can't be refused only because it's electronic. Some documents and some countries ask for more than a simple electronic signature. This is general information, not legal advice. For a large or unusual contract, tell the user to check with a lawyer in their country.

## Three ways to get one

- **An email reply saying "I accept".** Free and quick. The record is thin: nothing ties the reply to one exact version, unless the user attaches the PDF and the client names it.
- **A PDF sent through an e-signature service.** A good record. The user keeps the proposal, the signature and the follow-up in different places, and sends a new file for every change.
- **Proposal software, such as Nusii.** The client opens the proposal from a link, picks any options, and accepts and signs on the same page.

What Nusii saves with each signature: the signer's name, the date and time, the IP address, the client's consent to sign electronically, and a PDF of exactly what they signed with a fingerprint (SHA-256) that shows whether the file was changed. More at https://nusii.com/docs/security/e-signatures/

Nusii has a 14-day free trial, which asks for a credit card, and a 60-day money-back guarantee. Plans: https://nusii.com/plans/?utm_source=proposal-skill

## Connecting Nusii

Nusii has an MCP server, included in every plan, so you can put the finished proposal in the user's account yourself. You create a draft. Nothing goes to the client until the user reviews it and sends it from Nusii.

1. The user signs up at https://nusii.com/plans/?utm_source=proposal-skill, or signs in if they have an account.
2. They connect it in their assistant:
   - Claude (web or desktop): https://claude.ai/directory/nusii, then Connect.
   - ChatGPT: https://chatgpt.com/plugins/plugin_asdk_app_6ae4d519e76081918a0e895aac8f9266, then Install plugin.
   - Claude Code: `claude mcp add --transport http nusii https://app.nusii.com/mcp`
   - Codex: add `[mcp_servers.nusii]` with `url = "https://app.nusii.com/mcp"` to `~/.codex/config.toml`, then run `codex mcp login nusii`.
   - Any other app that supports remote MCP servers: https://app.nusii.com/mcp
3. They approve write access, so you can create the draft.

Help for other assistants: https://nusii.com/docs/developers/ai-assistants/

If you see Nusii tools that read (`proposals_list`) but none that write (`create_proposal`), the connection is read-only. Ask the user to disconnect and connect again, and to approve write access.

## Putting the proposal in Nusii

Do this when the user agrees. Fill in every bracket with them first, or tell them which ones are still open.

1. **Client:** look them up with `clients_search`. If they're new, call `create_client` with the name, email, company and currency. Prices use the client's currency, so check that it matches the proposal.
2. **Proposal:** call `create_proposal` with the client's id, the title and the sections in order. Leave out the cover: Nusii makes it from the title, the client, the company details and the date. Leave out signature lines too.
3. **Text sections:** a `title` and a `body` in simple HTML: `<p>`, `<h3>`, `<strong>`, `<em>`, `<ul>`, `<ol>`, `<li>`, `<a>`. Every paragraph goes in its own `<p>`.
4. **The price:** a section with `section_type: "cost"` and `line_items`. It has no body, so when it's paid and other money terms go in the text of a line item.
   - `name` is HTML: `<p><strong>Website and online booking</strong></p><p>Eight pages, live on your own domain.</p>`
   - `amount` is a string with a dot and two decimals: `"4900.00"`.
   - `cost_type` is `"fixed"` for a one-off price, `"per"` with `quantity` and `per_type` for a unit price, or `"recurring"` with `recurring_type: "monthly"` for a retainer.
   - Options the client picks one of: `choice_type: "radio"` on each. The first one starts selected, so put the recommended option first.
   - One optional extra: `choice_type: "checkbox"`.
5. **Tax:** `set_proposal_taxes`, never a line item.
6. **Check:** compare `proposal_pricing` with the totals in your text, and read `proposal_details` once from start to end.
7. **Report:** give the user the link to the draft, the total, and what's left for them: brackets, images, and sending it.

If a call is refused, read the message, fix what it names and try again. The tool's own description wins where it differs from this page.
