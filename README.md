# my-bsl-http-server

A small HTTP server written in the Bonezegei Scripting Language (BSL). It
listens on port `8080` and serves a home page, an about page, and a custom 404
page.

## Requirements

- Bonezegei runtime
- The BSL socket library

## Run

From the repository root, start the BSL server with:

```sh
bonezegei src/http.bzg
```

For a working local preview on port `8082` (use this to view and screenshot the
routes if the BSL socket module is unavailable), start:

```sh
python3 preview_server.py
```

Then visit:

- <http://localhost:8082/> for the landing page
- <http://localhost:8082/about> for project information
- <http://localhost:8082/anything> for the custom 404 page

You can also open `index.html` directly for a standalone landing-page preview.
- Any other path for the custom 404 page

The `.bzg` source files are configured to use JavaScript syntax highlighting
on GitHub through `.gitattributes`.
