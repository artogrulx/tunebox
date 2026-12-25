import java.util.Properties

plugins {
    id("com.android.application")
}

// The web player lives in web/index.html at the repo root. It is copied into the app's assets at build time,
// so there is only one copy of the player to maintain.
val copyWeb by tasks.registering(Copy::class) {
    from(rootProject.projectDir.parentFile.resolve("web/index.html"))
    into(layout.projectDirectory.dir("src/main/assets"))
}
tasks.named("preBuild") { dependsOn(copyWeb) }

// Release signing reads android/keystore.properties (git-ignored) or the TUNEBOX_* environment variables used in CI.
val signingProps = Properties().apply {
    val file = rootProject.file("keystore.properties")
    if (file.exists()) file.inputStream().use { load(it) }
}
fun signingValue(key: String, env: String): String? =
    System.getenv(env)?.takeIf { it.isNotBlank() } ?: signingProps.getProperty(key)?.takeIf { it.isNotBlank() }

val releaseStore = signingValue("storeFile", "TUNEBOX_KEYSTORE_PATH")

android {
    namespace = "app.tunebox"
    compileSdk = 35

    defaultConfig {
        applicationId = "app.tunebox"
        minSdk = 26
        targetSdk = 35
        versionCode = 2
        versionName = "1.1.0"
    }

    signingConfigs {
        if (releaseStore != null) {
            create("release") {
                storeFile = file(releaseStore)
                storePassword = signingValue("storePassword", "TUNEBOX_KEYSTORE_PASSWORD")
                keyAlias = signingValue("keyAlias", "TUNEBOX_KEY_ALIAS")
                keyPassword = signingValue("keyPassword", "TUNEBOX_KEY_PASSWORD")
            }
        }
    }

    buildTypes {
        release {
            isMinifyEnabled = false
            // Without a release keystore, the release APK is signed with the debug key so local builds still work.
            signingConfig = if (releaseStore != null) signingConfigs.getByName("release") else signingConfigs.getByName("debug")
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
}

dependencies {
    implementation("androidx.activity:activity:1.10.1")
    implementation("androidx.webkit:webkit:1.12.1")
}
