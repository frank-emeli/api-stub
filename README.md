# Flask Catch-All HTTP Service

This is a minimal Flask service that mocks REST endpoints.

## Running locally
### Set up stubs
Ensure that you have a `stubs.json` file. This defines how responses are handled. You can simply copy the `stubs.example.json` and rename it to `stubs.json`.

### Start the service
#### Directly
1. Run inside a virtual environment

2. Install dependencies:
   pip install -r requirements.txt

3. Run:
   python app.py

#### Docker
Run 
```bash
docker rm -f <name> && docker build -t <name> . && docker run --name <name> --network <network_name> -p 5000:<port> <name>
```
E.g.
```bash
docker rm -f catchall && docker build -t catchall . && docker run --name catchall --network default -p 5000:5000 catchall
```
The `--network` flag is optional
