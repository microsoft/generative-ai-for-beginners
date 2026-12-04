using System.ComponentModel;
using System.Text.Json;
using Azure.AI.Projects;
using Azure.Identity;
using dotenv.net;
using Microsoft.Agents.AI;
using Microsoft.Extensions.AI;

// Run from 17-ai-agents so both language examples use the same .env.
if (File.Exists(".env"))
{
    DotEnv.Load(new DotEnvOptions(
        envFilePaths: [".env"],
        overwriteExistingVars: false,
        ignoreExceptions: false));
}

string endpoint = Environment.GetEnvironmentVariable("FOUNDRY_PROJECT_ENDPOINT")
    ?? throw new InvalidOperationException("Set FOUNDRY_PROJECT_ENDPOINT.");
string model = Environment.GetEnvironmentVariable("FOUNDRY_MODEL")
    ?? throw new InvalidOperationException("Set FOUNDRY_MODEL.");

AIAgent agent = new AIProjectClient(new Uri(endpoint), new DefaultAzureCredential())
    .AsAIAgent(
        model: model,
        name: "CourseAssistant",
        instructions: "Explain fictional course policies using the policy tool. Never present demo policies as real.",
        tools: [AIFunctionFactory.Create(GetCoursePolicy)]);

string statePath = Path.Combine(".state", "dotnet-session.json");
AgentSession session = File.Exists(statePath)
    ? await agent.DeserializeSessionAsync(
        JsonSerializer.Deserialize<JsonElement>(await File.ReadAllTextAsync(statePath)))
    : await agent.CreateSessionAsync();

Console.WriteLine(await agent.RunAsync("What is our demo assessment policy?", session));
Directory.CreateDirectory(".state");
await File.WriteAllTextAsync(statePath, (await agent.SerializeSessionAsync(session)).GetRawText());

AgentSession resumed = await agent.DeserializeSessionAsync(
    JsonSerializer.Deserialize<JsonElement>(await File.ReadAllTextAsync(statePath)));
Console.WriteLine(await agent.RunAsync("How many retries did you just mention?", resumed));
await File.WriteAllTextAsync(statePath, (await agent.SerializeSessionAsync(resumed)).GetRawText());

[Description("Look up a fictional course policy: assessment or accessibility.")]
static string GetCoursePolicy([Description("assessment or accessibility")] string topic) =>
    topic switch
    {
        "assessment" => "Demo policy: learners may retry each practice quiz twice.",
        "accessibility" => "Demo policy: every recorded lesson must have captions.",
        _ => throw new ArgumentException("Choose assessment or accessibility.", nameof(topic))
    };
