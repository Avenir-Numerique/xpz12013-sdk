// Version models (Annexe A).
namespace XpZ12013.Sdk.Models;

/// <summary>Version information of the API service (GET /v1/versions, norm v1.4.0).</summary>
public class ApiVersionInfo
{
    /// <summary>Version of the norm interface implemented by the platform (e.g. "1.4.0").</summary>
    [JsonPropertyName("apiVersion")]
    public string ApiVersion { get; set; } = string.Empty;

    /// <summary>
    /// Build version of the platform component. The swagger lists it as required without
    /// describing it, so platforms may omit it.
    /// </summary>
    [JsonPropertyName("buildVersion")]
    public string? BuildVersion { get; set; }
}
