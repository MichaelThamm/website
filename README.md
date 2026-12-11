
# Welcome
This is a repo to host a website using:
* [Flask](https://flask.palletsprojects.com/en/3.0.x/) - Python web framework
* [Docker](https://www.docker.com/) - containerization
* [Heroku](https://dashboard.heroku.com/apps) - hosting provider
* [GitHub Actions](https://github.com/MichaelThamm/website/actions/workflows/heroku-deploy.yml) - automation & integration
  * [Lighthouse](https://github.com/marketplace/actions/lighthouse-ci-action) - web anaylsis tool

## Hosted on the Web
* My page can be found at [www.michaelthamm.com](http://www.michaelthamm.com) which uses some of the Youtube videos to set up a paid custom domain or you can do it free using the herokuapp.com domain.

## Run locally without Docker

For a quick design preview, you only need Python 3. From the repository root, run:

```sh
python3 serve.py
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/). Edit `app/templates/index.html` or `app/static/style.css` and refresh the browser to see changes. Press Ctrl+C to stop the server. If port 8000 is in use, choose another with `python3 serve.py --port 8080`.

This is a static preview, not the Flask application. It serves the current HTML and assets without installing dependencies, but does not run Flask routes or Jinja template rendering. The Docker-based `run-docker.sh` is still available if needed.

Both the preview server and Flask respond to `GET /health` and `HEAD /health` with HTTP 200. This is a process liveness check, not a check of external services.

### Preview from a Multipass VM

Run this inside the VM, from the repository root:

```sh
python3 serve.py --host 0.0.0.0
```

On your host, run `multipass list` and find the VM's IPv4 address. Open `http://<VM-IP>:8000/` in your host browser, replacing `<VM-IP>` with that address. If you changed the port with `--port`, use that port in the URL. If it doesn't connect, check that the VM is running and that your firewall permits connections to that port.

Binding to `0.0.0.0` makes the preview available on all VM network interfaces, potentially including other devices. Use it only on a trusted network and stop it with Ctrl+C when finished. Without `--host`, the server listens on localhost only.

## CI/CD Automation
![Actions Workflow](https://github.com/MichaelThamm/website/blob/main/readme-samples/worfklow.png)
* The generic workflow follows:
  * __build__
    * Test the website page reference URLs for failure.
    * Build the docker image
    * Push the docker image to DockerHub
  * __deploy__
    * Push the application to Heroku resource
  * __test-deployed__
    * Run lighthouse to test the metrics of the deployed webpage
![Lighthouse Results Summary](https://github.com/MichaelThamm/website/blob/main/readme-samples/lighthouse-results-1.png)
![Lighthouse Speed Results](https://github.com/MichaelThamm/website/blob/main/readme-samples/lighthouse-results-2.png)

## Execute CI/CD
* Create a tag
```
git tag vX.X.X
```
* Push the tag to heroku
```
git push origin vX.X.X
```

# Supporting References
- [Docker-Flask](https://www.freecodecamp.org/news/how-to-dockerize-a-flask-app/)
- [Flask-Web-App](https://www.digitalocean.com/community/tutorials/how-to-make-a-web-application-using-flask-in-python-3)
- [Heroku-Flask](https://realpython.com/flask-by-example-part-1-project-setup/)
- [Website-Templates](https://www.w3schools.com/w3css/w3css_templates.asp)
- [This-Website's-Template](https://www.w3schools.com/w3css/tryit.asp?filename=tryw3css_templates_parallax&stacked=h)
