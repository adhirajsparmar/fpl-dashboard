# FPL dashboard – setup (about 10 minutes)

1. Create a free account at github.com.
2. Click "+" (top right) > New repository. Name: fpl-dashboard. Choose Public. Create.
3. On the new repo page click "uploading an existing file". Drag in these 4 files from the zip: index.html, data.json, refresh.py, README.md. Click Commit changes.
4. Add the schedule file: Add file > Create new file. In the name box type exactly:  .github/workflows/refresh.yml
   Paste the contents of refresh.yml from the zip into the editor. Click Commit changes.
5. Settings > Actions > General > scroll to "Workflow permissions" > choose "Read and write permissions" > Save.
6. Settings > Pages > Source: "Deploy from a branch" > Branch: main, folder: / (root) > Save.
   After a minute the page shows your site address: https://<your-username>.github.io/fpl-dashboard/
7. Test the refresh: Actions tab > "Refresh FPL data" > Run workflow. It should finish green in under a minute.
   Open data.json in the repo: the "updated" time should be new. If the run fails, send me the error text.

After that it refreshes every 3 hours by itself. Share the site address with the group.
