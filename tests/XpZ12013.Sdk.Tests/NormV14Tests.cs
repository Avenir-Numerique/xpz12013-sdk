using System.Net;
using System.Net.Http;
using System.Reflection;
using System.Text.Json;
using XpZ12013.Sdk.Models;

namespace XpZ12013.Sdk.Tests;

/// <summary>
/// Conformance tests for the AFNOR XP Z12-013 v1.4.0 schema changes: new enum values, reading
/// of v1.3.0 flows and the versions endpoint.
/// </summary>
public class NormV14Tests
{
    [Theory]
    [InlineData(FlowType.StateCustomerTransactionReport, "StateCustomerTransactionReport")]
    [InlineData(FlowType.StateCustomerTransactionReportLC, "StateCustomerTransactionReportLC")]
    [InlineData(FlowType.StateSupplierTransactionReport, "StateSupplierTransactionReport")]
    [InlineData(FlowType.StateSupplierTransactionReportLC, "StateSupplierTransactionReportLC")]
    public void FlowType_V14Values_RoundTrip(FlowType value, string wire)
    {
        Assert.Equal($"\"{wire}\"", JsonSerializer.Serialize(value));
        Assert.Equal(value, JsonSerializer.Deserialize<FlowType>($"\"{wire}\""));
    }

    [Theory]
    [InlineData("StateTransactionReport")]
    [InlineData("StateTransactionReportLC")]
    public void FlowType_ValuesRemovedInV14_AreObsoleteButReadable(string wire)
    {
        Assert.Equal(wire, JsonSerializer.Deserialize<FlowType>($"\"{wire}\"").ToString());
        Assert.NotNull(typeof(FlowType).GetField(wire)!.GetCustomAttribute<ObsoleteAttribute>());
    }

    [Fact]
    public void FlowSyntax_And_ProcessingRule_V14Values_RoundTrip()
    {
        Assert.Equal("\"Custom\"", JsonSerializer.Serialize(FlowSyntax.Custom));
        Assert.Equal(FlowSyntax.Custom, JsonSerializer.Deserialize<FlowSyntax>("\"Custom\""));
        Assert.Equal("\"BInt2G\"", JsonSerializer.Serialize(ProcessingRule.BInt2G));
        Assert.Equal(ProcessingRule.BInt2G, JsonSerializer.Deserialize<ProcessingRule>("\"BInt2G\""));
        // The norm text uses this casing.
        Assert.Equal(ProcessingRule.BInt2G, JsonSerializer.Deserialize<ProcessingRule>("\"Bint2G\""));
    }

    [Fact]
    public async Task SearchFlowsAsync_ReadsV13AndV14FlowsInTheSameResponse()
    {
        var (client, _) = CreateClient("""
            { "limit": 25,
              "results": [
                { "flowId": "f-13", "flowType": "StateTransactionReport", "flowSyntax": "FRR" },
                { "flowId": "f-14", "flowType": "StateSupplierTransactionReport", "flowSyntax": "FRR" },
                { "flowId": "f-custom", "flowType": "CustomerInvoice", "flowSyntax": "Custom", "processingRule": "BInt2G" } ] }
            """);

        var result = await client.SearchFlowsAsync(new SearchFlowParams { Where = new SearchFlowFilters() });

        Assert.True(result.IsSuccess);
        Assert.Equal(3, result.Data!.Results.Count);
        Assert.Equal(FlowType.StateSupplierTransactionReport, result.Data.Results[1].FlowType);
        Assert.Equal(FlowSyntax.Custom, result.Data.Results[2].FlowSyntax);
    }

    [Theory]
    [InlineData("""{ "apiVersion": "1.4.0", "buildVersion": "2026.12.1" }""", "2026.12.1")]
    [InlineData("""{ "apiVersion": "1.4.0" }""", null)]
    public async Task GetFlowVersionsAsync_CallsVersionsEndpoint(string body, string? expectedBuild)
    {
        var (client, handler) = CreateClient(body);

        var result = await client.GetFlowVersionsAsync();

        Assert.True(result.IsSuccess);
        Assert.Equal("https://flow.test/flow-service/v1/versions", handler.Requests[0].RequestUri!.AbsoluteUri);
        Assert.Equal("1.4.0", result.Data!.ApiVersion);
        Assert.Equal(expectedBuild, result.Data.BuildVersion);
    }

    private static (XpZ12013Client Client, StubHttpHandler Handler) CreateClient(string body)
    {
        var handler = new StubHttpHandler((_, _) => StubHttpHandler.Json(HttpStatusCode.OK, body));
        var client = new XpZ12013Client(new XpZ12013ClientOptions
        {
            FlowServiceBaseUrl = "https://flow.test/flow-service",
            DirectoryServiceBaseUrl = "https://dir.test/directory-service",
            UseOAuth2 = false,
            BearerToken = "test-token"
        }, new HttpClient(handler));
        return (client, handler);
    }
}
