using System.Globalization;
using System.Text;
using XpZ12013.Sdk.Models;
using Xunit;

namespace XpZ12013.Sdk.IntegrationTests;

/// <summary>
/// Submits fictitious flows to the Neotimo simulator, then reads them back. The simulator is the only
/// one to derive the acknowledgement from the end of the tracking id: the expected answers prove that a
/// test key never reaches the live circuit. Skipped on any other platform, where a submission could be real.
/// </summary>
[Trait("Category", "Integration")]
public sealed class FlowSubmissionIntegrationTests(SandboxFixture fixture) : IClassFixture<SandboxFixture>
{
    [NeotimoSandboxTheory]
    [InlineData("9999", FlowAckStatus.Ok)]
    [InlineData("0001", FlowAckStatus.Error)]
    [InlineData("0003", FlowAckStatus.Pending)]
    public async Task SubmittedFlow_IsServedByTheSimulator(string scenario, FlowAckStatus expected)
    {
        var trackingId = string.Create(
            CultureInfo.InvariantCulture, $"SDK-CI-{DateTimeOffset.UtcNow:yyyyMMddHHmmssfff}-{scenario}");
        using var file = new MemoryStream(Encoding.UTF8.GetBytes($"<test>Fictitious flow {trackingId}</test>"));

        var submitted = await fixture.Client!.CreateFlowAsync(
            new FlowInfo { Name = "sdk-ci.xml", FlowSyntax = FlowSyntax.UBL, TrackingId = trackingId }, file, "sdk-ci.xml");

        Assert.True(submitted.IsSuccess, $"HTTP {submitted.StatusCode}: {submitted.ErrorMessage}");
        var flowId = submitted.Data!.FlowId;
        Assert.True(Guid.TryParse(flowId, out _), $"Not a simulator identifier: '{flowId}'.");

        var read = await fixture.Client.GetFlowMetadataAsync(new FlowId(flowId));

        Assert.True(read.IsSuccess, $"HTTP {read.StatusCode}: {read.ErrorMessage}");
        Assert.Equal(flowId, read.Data!.FlowId);
        Assert.Equal(trackingId, read.Data.TrackingId);
        Assert.Equal(expected, read.Data.Acknowledgement?.Status);
    }
}
