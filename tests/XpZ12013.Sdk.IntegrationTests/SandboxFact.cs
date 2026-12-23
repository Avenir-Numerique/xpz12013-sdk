using Xunit;

namespace XpZ12013.Sdk.IntegrationTests;

/// <summary>
/// A <see cref="FactAttribute"/> that auto-skips when the sandbox environment variables are
/// not configured. Integration tests therefore run in CI (secrets provided) and are skipped
/// locally / on forks without leaking credentials.
/// </summary>
public sealed class SandboxFactAttribute : FactAttribute
{
    public SandboxFactAttribute()
    {
        if (!SandboxConfig.IsConfigured)
            Skip = "Sandbox non configuré — définir XPZ_API_KEY (Neotimo), ou XPZ_FLOW_URL, XPZ_DIRECTORY_URL, XPZ_CLIENT_ID, XPZ_CLIENT_SECRET, XPZ_TOKEN_URL.";
    }
}

/// <summary>
/// A <see cref="TheoryAttribute"/> for the tests that write: it runs only with a Neotimo test key, on the
/// Neotimo API (or a local server). A submission to another platform could be a real one.
/// </summary>
public sealed class NeotimoSandboxTheoryAttribute : TheoryAttribute
{
    public NeotimoSandboxTheoryAttribute()
    {
        if (!SandboxConfig.IsNeotimoSandbox)
            Skip = "Dépôt réservé au simulateur Neotimo — définir XPZ_API_KEY avec une clé ak_test_…, sans autre XPZ_FLOW_URL.";
    }
}

/// <summary>
/// Reads the sandbox connection settings from environment variables: either a Neotimo sandbox key
/// alone, or the URLs and OAuth2 credentials of any platform.
/// </summary>
public static class SandboxConfig
{
    private const string NeotimoUrl = "https://api.neotimo.com";

    public static string? ApiKey => Read("XPZ_API_KEY");
    public static bool UseApiKey => ApiKey is not null;

    public static string? FlowUrl => Read("XPZ_FLOW_URL") ?? (UseApiKey ? $"{NeotimoUrl}/flow-service" : null);
    public static string? DirectoryUrl => Read("XPZ_DIRECTORY_URL") ?? (UseApiKey ? $"{NeotimoUrl}/directory-service" : null);
    public static string? ClientId => Read("XPZ_CLIENT_ID");
    public static string? ClientSecret => Read("XPZ_CLIENT_SECRET");
    public static string? TokenUrl => Read("XPZ_TOKEN_URL");

    public static bool IsConfigured =>
        UseApiKey ||
        (FlowUrl is not null && DirectoryUrl is not null &&
         ClientId is not null && ClientSecret is not null && TokenUrl is not null);

    /// <summary>A test key, sent to Neotimo or to this machine: the only case where writing is safe.</summary>
    public static bool IsNeotimoSandbox =>
        ApiKey?.StartsWith("ak_test_", StringComparison.Ordinal) == true &&
        Uri.TryCreate(FlowUrl, UriKind.Absolute, out var url) &&
        (url.IsLoopback || (url.Scheme == Uri.UriSchemeHttps && url.Host == new Uri(NeotimoUrl).Host));

    // An undefined GitHub secret reaches the job as an empty variable.
    private static string? Read(string name) =>
        Environment.GetEnvironmentVariable(name) is { } value && !string.IsNullOrWhiteSpace(value) ? value.Trim() : null;
}
