namespace XpZ12013.Sdk;

// Supervisor operations (healthchecks, versions).
public sealed partial class XpZ12013Client
{
    /// <summary>Checks whether the Flow Service is up and running.</summary>
    public Task<ApiResult> CheckFlowHealthAsync(CancellationToken cancellationToken = default)
        => SendHealthAsync(FlowUrl("/v1/healthcheck"), cancellationToken);

    /// <summary>Checks whether the Directory Service is up and running.</summary>
    public Task<ApiResult> CheckDirectoryHealthAsync(CancellationToken cancellationToken = default)
        => SendHealthAsync(DirectoryUrl("/v1/healthcheck"), cancellationToken);

    /// <summary>
    /// Gets the API and build versions of the Flow Service (norm v1.4.0). Platforms still on
    /// v1.3.0 do not expose this endpoint and return a failed result.
    /// </summary>
    public Task<ApiResult<ApiVersionInfo>> GetFlowVersionsAsync(CancellationToken cancellationToken = default)
        => GetAsync<ApiVersionInfo>(FlowUrl("/v1/versions"), null, BuildHeaders(), cancellationToken);
}
