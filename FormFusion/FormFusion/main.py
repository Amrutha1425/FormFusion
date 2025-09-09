from src.form_handler import agent
from src.routing import protocol

if __name__ == "__main__":
    agent.include(protocol)
    agent.run()
