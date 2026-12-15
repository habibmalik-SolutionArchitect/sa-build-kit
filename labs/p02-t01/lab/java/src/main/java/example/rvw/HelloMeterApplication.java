package example.rvw;

import java.util.Map;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

@SpringBootApplication
@RestController
public class HelloMeterApplication {

    private static final Map<String, Long> LATEST = Map.of("40012345", 472345L);

    public static void main(String[] args) {
        SpringApplication.run(HelloMeterApplication.class, args);
    }

    @GetMapping("/readings/latest")
    public Map<String, Object> latest(@RequestParam(defaultValue = "40012345") String account) {
        long litres = LATEST.get(account);
        return Map.of(
            "account_number", account,
            "register_litres", litres,
            "register_m3", String.format("%d.%03d", litres / 1000, litres % 1000),
            "runtime", "JVM");
    }
}
