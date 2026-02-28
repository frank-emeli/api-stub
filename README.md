# Flask Catch-All HTTP Service

This is a minimal Flask service that mocks REST endpoints.

## Running locally
### Set up stubs
Ensure that you have JSON stubs inside the `stubs` directory. You can simply make a copy of the `stubs/_example.json` file and edit where needed. 
You can have any number of stubs files inside the `stubs` directory, however, they must all have the `.json` file extension and can be named anything. 
It is important to note that stub files that begin with an underscore (_) will be ignored.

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
