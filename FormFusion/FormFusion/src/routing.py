from uagents import Protocol

protocol = Protocol(name="form_protocol")

@protocol.on_message("form_query")
async def handle_query(ctx, sender, msg):
    ctx.logger.info(f"Query from {sender}: {msg}")
    return {"response": "Form service active"}
