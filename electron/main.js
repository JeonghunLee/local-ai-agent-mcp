const { app, BrowserWindow, net, protocol, shell } = require("electron");
const fs = require("fs");
const path = require("path");
const { pathToFileURL } = require("url");

const SITE_DIR = path.join(__dirname, "site");
const ORIGIN = "app://site";

// The MkDocs search worker does not run on file://, so the site has its own scheme.
protocol.registerSchemesAsPrivileged([
  { scheme: "app", privileges: { standard: true, secure: true, supportFetchAPI: true } },
]);

function resolveSiteFile(url) {
  let target;
  try {
    target = path.join(SITE_DIR, decodeURIComponent(new URL(url).pathname));
  } catch {
    return null;
  }
  if (target !== SITE_DIR && !target.startsWith(SITE_DIR + path.sep)) {
    return null;
  }
  if (fs.existsSync(target) && fs.statSync(target).isDirectory()) {
    target = path.join(target, "index.html");
  }
  return fs.existsSync(target) ? target : null;
}

function openExternal(url) {
  if (/^https?:/.test(url)) {
    shell.openExternal(url);
  }
}

function createWindow() {
  const window = new BrowserWindow({ width: 1280, height: 860, autoHideMenuBar: true });
  window.webContents.setWindowOpenHandler(({ url }) => {
    if (url.startsWith(`${ORIGIN}/`)) {
      window.loadURL(url);
    } else {
      openExternal(url);
    }
    return { action: "deny" };
  });
  window.webContents.on("will-navigate", (event, url) => {
    if (!url.startsWith(`${ORIGIN}/`)) {
      event.preventDefault();
      openExternal(url);
    }
  });
  window.loadURL(`${ORIGIN}/index.html`);
}

app.whenReady().then(() => {
  protocol.handle("app", (request) => {
    const file = resolveSiteFile(request.url);
    return file
      ? net.fetch(pathToFileURL(file).toString())
      : new Response("Not found", { status: 404 });
  });
  createWindow();
});

app.on("window-all-closed", () => app.quit());

module.exports = { resolveSiteFile };
