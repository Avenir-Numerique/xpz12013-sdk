package fr.neotimo.xpz12013.flow;

import static org.junit.jupiter.api.Assertions.assertEquals;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.sun.net.httpserver.HttpServer;
import fr.neotimo.xpz12013.flow.api.VersionApi;
import fr.neotimo.xpz12013.flow.model.FlowSyntax;
import fr.neotimo.xpz12013.flow.model.FlowType;
import fr.neotimo.xpz12013.flow.model.ProcessingRule;
import fr.neotimo.xpz12013.flow.model.Version;
import java.net.InetAddress;
import java.net.InetSocketAddress;
import java.nio.charset.StandardCharsets;
import java.util.concurrent.atomic.AtomicReference;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.EnumSource;
import org.junit.jupiter.params.provider.ValueSource;

/** Nouveautés de la norme XP Z12-013 v1.4.0 dans le client Java Flow. */
class NormV14Test {

    private final ObjectMapper json = new ApiClient().getObjectMapper();

    @ParameterizedTest
    @EnumSource(FlowType.class)
    void everyFlowTypeRoundTrips(FlowType type) throws Exception {
        assertEquals(type, json.readValue(json.writeValueAsString(type), FlowType.class));
    }

    /** Les deux derniers types sont retirés par la v1.4.0 mais restent émis par les plateformes v1.3.0. */
    @ParameterizedTest
    @ValueSource(strings = {
        "StateCustomerTransactionReport", "StateCustomerTransactionReportLC",
        "StateSupplierTransactionReport", "StateSupplierTransactionReportLC",
        "StateTransactionReport", "StateTransactionReportLC"
    })
    void newAndRetiredFlowTypesAreRead(String value) throws Exception {
        assertEquals(value, json.readValue('"' + value + '"', FlowType.class).getValue());
    }

    @Test
    void customSyntaxAndBInt2GAreRead() throws Exception {
        assertEquals(FlowSyntax.CUSTOM, json.readValue("\"Custom\"", FlowSyntax.class));
        assertEquals(ProcessingRule.B_INT2_G, json.readValue("\"BInt2G\"", ProcessingRule.class));
    }

    @Test
    void getVersionsCallsTheRouteAndReadsTheBody() throws Exception {
        AtomicReference<String> request = new AtomicReference<>();
        HttpServer server = HttpServer.create(new InetSocketAddress(InetAddress.getLoopbackAddress(), 0), 0);
        server.createContext("/", exchange -> {
            request.set(exchange.getRequestMethod() + " " + exchange.getRequestURI().getPath());
            byte[] body = "{\"apiVersion\":\"1.4.0\",\"buildVersion\":\"9.9.9\"}".getBytes(StandardCharsets.UTF_8);
            exchange.getResponseHeaders().add("Content-Type", "application/json");
            exchange.sendResponseHeaders(200, body.length);
            exchange.getResponseBody().write(body);
            exchange.close();
        });
        server.start();
        try {
            ApiClient client = new ApiClient();
            client.updateBaseUri("http://127.0.0.1:" + server.getAddress().getPort());

            Version version = new VersionApi(client).v1VersionsGet();

            assertEquals("GET /v1/versions", request.get());
            assertEquals("1.4.0", version.getApiVersion());
            assertEquals("9.9.9", version.getBuildVersion());
        } finally {
            server.stop(0);
        }
    }
}
