var latest = new Dictionary<string, long> { ["40012345"] = 472345 };

var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

app.MapGet("/readings/latest", (string account = "40012345") =>
{
    long litres = latest[account];
    return new
    {
        account_number = account,
        register_litres = litres,
        register_m3 = $"{litres / 1000}.{litres % 1000:D3}",
        runtime = ".NET"
    };
});

app.Run();
