using XpZ12013.Sdk;

namespace XpZ12013.Sdk.IntegrationTests;

/// <summary>
/// Builds a single <see cref="XpZ12013Client"/> from the sandbox environment, shared across a
/// test class. When the sandbox is not configured, <see cref="Client"/> is null and the
/// <see cref="SandboxFactAttribute"/> skips the tests before they touch it.
/// </summary>
public sealed class SandboxFixture : IDisposable
{
    private readonly HttpClient? _http;

    public XpZ12013Client? Client { get; }

    public SandboxFixture()
    {
        if (!SandboxConfig.IsConfigured)
            return;

        if (SandboxConfig.UseApiKey)
        {
            // A sandbox key must never be a production one: these tests run unattended.
            if (!SandboxConfig.ApiKey!.StartsWith("ak_test_", StringComparison.Ordinal))
                throw new InvalidOperationException("XPZ_API_KEY doit être une clé de bac à sable (ak_test_…).");

            _http = new HttpClient(new ApiKeyHandler(SandboxConfig.ApiKey));
            Client = new XpZ12013Client(new XpZ12013ClientOptions
            {
                FlowServiceBaseUrl = SandboxConfig.FlowUrl!,
                DirectoryServiceBaseUrl = SandboxConfig.DirectoryUrl!,
                UseOAuth2 = false,
                BearerToken = "unused" // Required by the options, replaced by ApiKeyHandler.
            }, _http);
            return;
        }

        Client = new XpZ12013Client(new XpZ12013ClientOptions
        {
            FlowServiceBaseUrl = SandboxConfig.FlowUrl!,
            DirectoryServiceBaseUrl = SandboxConfig.DirectoryUrl!,
            UseOAuth2 = true,
            ClientId = SandboxConfig.ClientId!,
            ClientSecret = SandboxConfig.ClientSecret!,
            TokenUrl = SandboxConfig.TokenUrl!
        });
    }

    public void Dispose()
    {
        Client?.Dispose();
        _http?.Dispose();
    }

    /// <summary>Authenticates with the Neotimo "X-Api-Key" header instead of the norm's Bearer token.</summary>
    private sealed class ApiKeyHandler(string apiKey) : DelegatingHandler(new HttpClientHandler())
    {
        protected override Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken cancellationToken)
        {
            request.Headers.Authorization = null;
            request.Headers.Remove("X-Api-Key");
            request.Headers.Add("X-Api-Key", apiKey);
            return base.SendAsync(request, cancellationToken);
        }
    }
}
