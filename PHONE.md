# Kuya Rod on Claude Free
For the enhanced 720p opening use the [browser steps](README.md#phone-or-pc-browser) and [AI prompt](SETUP-PROMPT.md). For repeat use, deploy the current cloudflare/worker.mjs once. If already connected, update your Worker code, keep its secrets and refresh the connector tools. A repository commit alone does not confirm deployment.


Keep this setup on Workers Free and standard GitHub-hosted runners in the public starter. The Worker handles small JSON messages. GitHub renders. No paid API, storage binding, custom domain or card is required. Stop if asked to purchase anything.

1. In your phone password manager generate a random 40-character alphanumeric password for BRIDGE_KEY. Save it privately. Never send credentials in chat.
2. [Create a fine-grained GitHub token](https://github.com/settings/personal-access-tokens/new) with an expiry, resource owner rodnie-x, only kuya-rod-setup selected, repository Actions read and write, and the required metadata read access. This goes only into the Cloudflare secret GH_RENDER_TOKEN. Renew it when it expires.
3. [Deploy to Cloudflare](https://deploy.workers.cloudflare.com/?url=https://github.com/rodnie-x/kuya-rod-setup). Use a new repository name if a copy is requested. Set the two secrets above. If the deploy screen does not request them, open the Worker → Settings → Variables and Secrets → Add, choose Secret, and deploy after adding both. Alternative without connecting GitHub to Cloudflare: create a Hello World Worker, replace the full editor contents with [worker.mjs](https://raw.githubusercontent.com/rodnie-x/kuya-rod-setup/main/cloudflare/worker.mjs), deploy, then set the two secrets. Only use reviewed code with these secrets.
4. Open the workers.dev address with /health appended. A true ready flag indicates both settings are present. It does not verify GitHub access.
5. In your phone browser open [Claude connectors](https://claude.ai/customize/connectors). Use desktop site mode if needed. Select Add → Add custom connector. Use the Worker HTTPS address ending in /mcp. Choose API key, set the header name to X-Bridge-Key and enter only BRIDGE_KEY. Authorization with Bearer also works. Connect, then enable Kuya Rod from the chat tools menu. Claude Free allows one custom connector.
6. Paste this into Claude.

> Run the public Kuya Rod opening using enhanced_preview once with {}. Never ask for source uploads or use bridge_test as a substitute. Check render_status with the returned ticket every 20 seconds. Return the run and downloadable artifact links. If tools are missing or pending, report that without resubmitting. Do not request credentials.

GitHub requires sign-in to download the ZIP. Extract the MP4 within one day. Use only public-safe material. Never submit private scripts. This download contains the result. Never send it back to Claude. See [writing prompts](GATEWAY.md) for the public_render format. Revoke the GitHub token and remove the Worker when retiring this setup.
